"""Written by an AI model, not read by a person.

M3: orbifold Chern numbers of the base pair (B, Delta), B = P^1 x P^1, Delta = (1/2)(sum of the twelve branch
curves of X5 / X_exc / X_max), and the numbers that enter the finiteness theorems quoted in MOONSHOT_M3.md
(Bogomolov; Bruin-Thomas-Varilly-Alvarado, Theorem 1.4; Miyaoka 2008, Theorem 1.3 (ii) and Remarks A, D).

Part 1 recomputes exactly (PARI, Q(zeta_24)) the points lying on two or more of the twelve curves.
Part 2: c_1^2(B, Delta) = (K_B + Delta)^2 and e_orb(B, Delta) = e(B - D) + (1/2) e(D - special points)
        + (number of double points)/4 + (number of triple points)/16.
Part 3: consistency with the invariants of the covers and the numbers of the criteria.
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/invariants.py
Needs cypari2 (not Sage).  A few seconds.
"""
import sys
from fractions import Fraction as Fr
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True                                  # leave no __pycache__ in the other folder
sys.path.insert(0, str(HERE.parent / 'xexc_curves'))
import xc_common as xc                                            # noqa: E402

pari = xc.pari
X, ONE, I, TPOL = xc.X, xc.ONE, xc.I, xc.TPOL
ZERO = 0 * ONE
ok = True
out = []

GR = {}
for name, s in (('+', I), ('-', -I)):
    GR['0' + name] = (s, ZERO, ZERO, ONE)
    GR['8' + name] = (ZERO, s, ONE, ZERO)
    GR['L' + name] = (ONE - s, ONE + s, ONE + s, ONE - s)
    GR['U' + name] = (ONE - s, -(ONE + s), ONE + s, -(ONE - s))


def norm(c):
    return 'oo' if c == 'oo' else str(pari.lift(c * ONE))


def val(k, x):
    """t = g_k(x)."""
    A, B, C, D = GR[k]
    if x == 'oo':
        return 'oo' if C == 0 else A / C
    den = C * x + D
    return 'oo' if den == 0 else (A * x + B) / den


def inv(k, t):
    """x with g_k(x) = t."""
    A, B, C, D = GR[k]
    # x = (D t - B)/(-C t + A)
    if t == 'oo':
        return 'oo' if C == 0 else -D / C
    den = -C * t + A
    return 'oo' if den == 0 else (D * t - B) / den


pts = {}        # (x, t) -> set of curve names


def add(x, t, names):
    pts.setdefault((norm(x), norm(t)), set()).update(names)


names = sorted(GR)
tang = 0
for a in range(8):
    for b in range(a + 1, 8):
        k, l = names[a], names[b]
        A, B, C, D = GR[k]
        A2, B2, C2, D2 = GR[l]
        q = (A * X + B) * (C2 * X + D2) - (A2 * X + B2) * (C * X + D)
        deg = int(pari.poldegree(q, X))
        found = 0
        if deg == 2:
            if pari.poldisc(pari.lift(q), X) * ONE == 0:
                tang += 1
            for r in pari.nfroots(TPOL, pari.lift(q)):
                xr = pari.Mod(r, TPOL)
                add(xr, val(k, xr), {k, l})
                found += 1
        else:
            add('oo', val(k, 'oo'), {k, l})
            found += 1
            if deg == 1:
                xr = -pari.polcoef(q, 0, X) / pari.polcoef(q, 1, X)
                add(xr, val(k, xr), {k, l})
                found += 1
            else:
                tang += 1
        ok &= (found == 2)
for k in names:
    for s in (I, -I):
        add(s, val(k, s), {k, 'x=' + norm(s)})
        add(inv(k, s), s, {k, 't=' + norm(s)})
for s in (I, -I):
    for s2 in (I, -I):
        add(s, s2, {'x=' + norm(s), 't=' + norm(s2)})
mult = [len(v) for v in pts.values()]
n2, n3, n4 = mult.count(2), mult.count(3), sum(1 for m in mult if m >= 4)
out.append('pairs of branch graphs that are tangent somewhere: %d' % tang)
out.append('points on two or more of the twelve curves: %d  (on exactly two: %d, on exactly three: %d, more: %d)'
           % (len(pts), n2, n3, n4))
ok &= (len(pts), n2, n3, n4, tang) == (60, 44, 16, 0, 0)
inc = {}
for v in pts.values():
    for c in v:
        inc[c] = inc.get(c, 0) + 1
out.append('special points on each curve: %s' % sorted(set(inc.values())))

# ---- Part 2 -----------------------------------------------------------------------------------------------------
eB = 4
e_curves_open = sum(2 - inc[c] for c in inc)              # twelve smooth rational curves minus the special points
ok &= (len(inc) == 12)
eD = e_curves_open + len(pts)
e_orb = Fr(eB - eD) + Fr(e_curves_open, 2) + Fr(n2, 4) + Fr(n3, 16)
c1sq = 2 * 3 * 3                                          # (K_B + Delta) = O(3,3):  O(-2,-2) + (1/2) O(10,10)
out.append('e(D) = %d, e(B - D) = %d, e(D minus special points) = %d' % (eD, eB - eD, e_curves_open))
out.append('orbifold Chern numbers of (B, Delta): c_1^2 = %d, c_2 = e_orb = %s; c_1^2 > c_2: %s; c_1^2 <= 3 c_2: %s'
           % (c1sq, e_orb, c1sq > e_orb, c1sq <= 3 * e_orb))
ok &= (e_orb == 12)

# ---- Part 3 -----------------------------------------------------------------------------------------------------
covers = {'X5': (32, 576, 768, 256), 'X_exc': (64, 1152, 1344, 384), 'X_max': (1024, 18432, 15360, 2048)}
for nm, (N, K2, c2, nodes) in covers.items():
    orb = N * e_orb
    good = (K2 == N * c1sq and orb == c2 - Fr(3 * nodes, 2))
    ok &= good
    s2 = Fr(K2 - c2, 6)
    btv = s2 + Fr(4 * nodes, 27)
    rr = s2 + Fr(nodes, 8)
    out.append('%s: degree %d, K^2 = %d, c_2 = %d, nodes %d; N c_1^2 = K^2 and N e_orb = c_2 - 3 nodes/2 = %s: %s'
               % (nm, N, K2, c2, nodes, orb, good))
    out.append('    K^2 > c_2 on the minimal resolution: %s;  (K^2 - c_2)/6 = %s;  + 4 nodes/27 = %s (> 0: %s);'
               '  + nodes/8 = %s (> 0: %s)' % (K2 > c2, s2, btv, btv > 0, rr, rr > 0))
    D = 3 * c2 - K2
    out.append('    3 c_2 - K^2 = %d; smooth rational curves: K.C <= %d; smooth curves of genus 1: K.C <= %d '
               '(Miyaoka, Remarks A and D as read)' % (D, D - 5, D))
    if K2 > c2:
        # Miyaoka 1.3 (ii) with C^2 <= (K.C)^2 / K^2 (Hodge index):  2 (x + 3 - 3g)^2 <= D (x^2/K2 + 3x + 6 - 6g)
        bounds = {}
        for g in (0, 1):
            # largest integer x with  K2*2*(x+3-3g)^2 <= D*(x^2 + K2*(3x + 6 - 6g))
            def holds(x):
                return 2 * K2 * (x + 3 - 3 * g)**2 <= D * (x * x + K2 * (3 * x + 6 - 6 * g))
            lo, hi = 1, 10**9
            assert holds(lo) and not holds(hi)
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if holds(mid):
                    lo = mid
                else:
                    hi = mid
            # the admissible set is an interval because the quadratic has positive leading coefficient 2 K2 - D
            assert 2 * K2 - D > 0
            bounds[g] = lo
        out.append('    Miyaoka 1.3 (ii) + Hodge index: curves of geometric genus 0 (singular): K.C <= %d; genus 1: '
                   'K.C <= %d' % (bounds[0], bounds[1]))
        top = max(bounds[0], bounds[1], D - 5)
        out.append('    hence for a component over a base curve of bidegree sum d = d_x + d_t with rank r '
                   '(K.C = 3 d 2^r): d <= %s' % ', '.join('%d (r = %d)' % (top // (3 * 2**r), r) for r in range(4)))
print('\n'.join(out))
print('# matches' if ok else '# DIFFERS')
