#!/usr/bin/env python3
"""Written by an AI model (ft), not read by a person.

Kill test for the recount: is the curve on which each committed Theta_4 output computes the bound the closing curve
of the census pairs it is credited to (closing_curves_192.tsv), up to isomorphism over Q, or its 2-isogenous curve
E' (same rank)?  Exact rational arithmetic, standard library only.

    python3 -I curve_match.py              the check
    python3 -I curve_match.py --negative   a wrong pairing (each output against another curve) must fail
"""
import os, re, sys, json
from fractions import Fraction as Fr

FT = os.path.dirname(os.path.abspath(__file__))
G = os.path.abspath(os.path.join(FT, '..'))  # scripts/census/g1_full (this file: scripts/census/g1_full/rerun_0_8_4/)
if '--root' in sys.argv:  # a checkout of the repository
    G = os.path.join(os.path.abspath(sys.argv[sys.argv.index('--root') + 1]), 'scripts', 'census', 'g1_full')


def invariants(a1, a2, a3, a4, a6):
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    c4 = b2 * b2 - 24 * b4
    c6 = -b2 ** 3 + 36 * b2 * b4 - 216 * b6
    disc = -b2 * b2 * b8 - 8 * b4 ** 3 - 27 * b6 * b6 + 9 * b2 * b4 * b6
    return Fr(c4), Fr(c6), Fr(disc)


def is_square(q):
    q = Fr(q)
    if q < 0:
        return False
    from math import isqrt
    n, d = q.numerator, q.denominator
    return isqrt(n) ** 2 == n and isqrt(d) ** 2 == d


def isomorphic(E1, E2):
    """Q-isomorphism of curves with j != 0, 1728: c4' = u^4 c4, c6' = u^6 c6 for some u in Q*."""
    c4, c6, D = invariants(*E1)
    d4, d6, D2 = invariants(*E2)
    assert D != 0 and D2 != 0
    if c4 == 0 or c6 == 0:
        raise ValueError('j = 0 or 1728 not handled')
    if c4 ** 3 * D2 != d4 ** 3 * D:  # j equal
        return False
    u2 = (d6 / c6) / (d4 / c4)  # = u^2
    return is_square(u2) and d4 == u2 * u2 * c4 and d6 == u2 ** 3 * c6


def two_isog(a, b):
    """y^2 = x(x^2 + a x + b)  ->  E': y^2 = x(x^2 - 2a x + a^2 - 4b)."""
    return (0, -2 * a, 0, a * a - 4 * b, 0)


def closing_models():
    cl = {}
    for l in open(os.path.join(G, 'closing_curves_192.tsv'), encoding='utf-8'):
        if l.startswith('#') or l.startswith('row\t') or not l.strip():
            continue
        w = l.rstrip('\n').split('\t')
        key = (tuple(map(int, w[4].split(','))), w[5])
        cl.setdefault(key, set()).add(tuple(int(x) for x in json.loads(w[6])))
        cl.setdefault(('pairs',) + key, set()).add((int(w[1]), int(w[2])))
    return cl


def theta_curves():
    out = []
    for f in sorted(os.listdir(G)):
        if not (f.startswith('rank_fisher_theta4') and f.endswith('.txt')) or 'negative' in f:
            continue
        t = open(os.path.join(G, f), encoding='utf-8').read()
        m = re.search(r'^E: y\^2 = x\(x\^2 \+ a x \+ b\), a = (-?\d+), b = (-?\d+)', t, re.M)
        r = re.search(r'RESULT: Theta_4\([^)]*\) on (\d+),(\d+) (E\+|D1) = 1/2', t) or \
            (re.search(r'RESULT: Theta_4\(y0, y1\)', t) and re.match(r'.*', '72,65 E+'))
        if not m or not r:
            continue
        if f == 'rank_fisher_theta4.txt':
            key = ((72, 65), 'E+')
        else:
            key = ((int(r.group(1)), int(r.group(2))), r.group(3))
        out.append((f, key, int(m.group(1)), int(m.group(2))))
    return out


def main(negative=False):
    cl = closing_models()
    th = theta_curves()
    keys = sorted(set(k for _, k, _, _ in th))
    bad = 0
    for f, key, a, b in th:
        target = key
        if negative:  # pair each output with the next curve in the list
            target = keys[(keys.index(key) + 1) % len(keys)]
        E = (0, a, 0, b, 0)
        Ep = two_isog(a, b)
        models = cl.get(target, set())
        hit = [('E' if isomorphic(E, M) else '') + ('/E\'' if isomorphic(Ep, M) else '') for M in models]
        ok = any(hit)
        pairs = sorted(cl.get(('pairs',) + target, set()))
        print('%-48s working curve a=%s.. b=%s..; closing curve %s of %d,%d (pairs %s): %s' % (
            f, str(a)[:8], str(b)[:8], target[1], target[0][0], target[0][1], ' '.join('%d,%d' % p for p in pairs),
            ('isomorphic to ' + ('the working curve E' if hit and hit[0].startswith('E') and not hit[0].startswith('/') else "E' (2-isogenous to the working curve)")) if ok else 'NO MATCH'))
        bad += not ok
    print('%d outputs, %d without a match' % (len(th), bad))
    return bad


if __name__ == '__main__':
    if '--negative' in sys.argv:
        bad = main(negative=True)
        print('negative: %s' % ('every wrong pairing refused' if bad == len(theta_curves()) else 'SOME WRONG PAIRING ACCEPTED'))
        sys.exit(0 if bad == len(theta_curves()) else 1)
    sys.exit(1 if main() else 0)
