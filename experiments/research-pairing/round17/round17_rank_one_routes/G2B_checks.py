"""Written by an AI model, not read by a person.

G2B_checks.py: tests of the ingredients of G2B-1 .. G2B-4 that the other scripts take for granted.
Run from the repository root:

    python3 -I experiments/research-pairing/round17_rank_one_routes/G2B_checks.py > .../G2B_checks.txt

C1 (the bounds B, U are used in the right direction and normalisation): on the integral model of each route, at
    the first 12 pairs, for j = 1..8:  -U <= h(X(j G)) - j^2 hhat(G) <= B  with (B, U) of
    exact_last_pair.height_bounds as recomputed in G2B_routes.BU (which returns B + U; here B and U separately);
    the largest observed (h - hhat)/B and (hhat - h)/U are printed.
C2 (the relation between the two maps, numerically): at 3 ratios per route and t in {2, 3, 1/2, 5/3}: the two
    abscissas X(phi_1), X(phi_2) of the route's docstring satisfy the curve equation up to a rational square
    factor times the product of forms named there (so they are abscissas of points over Q(sqrt(forms))), and the
    stated relation (X_2 = (m^2/n^2) X_1; X_1 X_2 = c^2; X_1 + X_2 = A).
C3 (trend of K far out): at pairs (r, s) with r up to 30001: hhat(section)/log M, (B + U + rel)/log M and K, for each
    route, whatever the rank (K is defined for every pair; the routes need rank 1 in addition).
C4 (the 2-descent classes at a solution, on a control): for V, the classes of phi_1(t), phi_2(t) are (2S, 2S, 1)
    and (2S, 1, 2S) times (F0, F4) resp. (F4, F8) classes: checked at t = 2, 3, 5/3 as identities of rational
    numbers modulo squares (the general identity is in G2B_sections.py part A).
Needs cypari2.  Deterministic.  About 1 minute.
"""
print('Written by an AI model, not read by a person.')
import sys
from math import log
from fractions import Fraction as Fr
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import G2B_lib as G  # noqa: E402
import G2B_routes as RT  # noqa: E402
pari = G.pari
ok = True
ROUTES = ('V', 'W', 'B+', 'B-', 'D')


def B_and_U(a2, a4, a6):
    E = pari.ellinit([0, a2, 0, a4, a6])
    D = int(E.disc()); c4 = int(E[9]); b2 = 4 * a2
    j = Fr(c4 ** 3, D); jsize = max(abs(j.numerator), j.denominator)
    lg = RT.lg
    common = lg(D) / 6 + (lg(j.numerator) - lg(j.denominator) if abs(j) > 1 else 0.0) / 6 + (max(0.0, lg(b2) - log(12)) if b2 else 0.0) + (log(2) if b2 else 0.0)
    return common + lg(jsize) / 12 + 1.946, common + 2.14


def hnaive(x):
    return max(RT.lg(pari.numerator(x)) if x != 0 else 0.0, RT.lg(pari.denominator(x)))


def P_of(R):
    g = R['G']
    return [pari(Fr(g[0]).numerator) / Fr(g[0]).denominator, pari(Fr(g[1]).numerator) / Fr(g[1]).denominator]


# C1
for name in ROUTES:
    worstB = worstU = 0.0; n_ = 0; viol = 0
    for (r, s) in G.pairs(8)[:12]:
        R = RT.route(name, r, s)
        a2, a4, a6 = R['E']
        E = pari.ellinit([0, a2, 0, a4, a6]); P = P_of(R)
        hG = float(pari.ellheight(E, P))
        B, U = B_and_U(a2, a4, a6)
        assert abs(B + U - RT.BU(a2, a4, a6)) < 1e-6
        for j in range(1, 9):
            Q = pari.ellmul(E, P, j)
            d = hnaive(Q[0]) - j * j * hG
            n_ += 1
            viol += not (-U - 1e-6 <= d <= B + 1e-6)
            worstB = max(worstB, d / B); worstU = max(worstU, -d / U)
    print('C1 %-2s: -U <= h(X(jG)) - j^2 hhat(G) <= B at %d of %d (pairs x j); max (h - hhat)/B = %.2f, max (hhat - h)/U = %.2f' % (name, n_ - viol, n_, worstB, worstU))
    ok = ok and viol == 0
# C2
def sqfree_ok(v):
    return v > 0 and bool(pari.issquare(v))


for name in ROUTES:
    good = tot = 0
    for (r, s) in ((2, 1), (5, 2), (7, 4)):
        R = RT.route(name, r, s)
        m, n = R['mn']; S = m * m + n * n
        a2, a4, a6 = R['E']
        f = lambda X: X ** 3 + a2 * X ** 2 + a4 * X + a6
        for t in (pari(2), pari(3), pari(1) / 2, pari(5) / 3):
            F0 = m * m + n * n * t ** 2; F8 = n * n + m * m * t ** 2; F4 = 2 * S * (t ** 2 + 1)
            LU = 4 * ((S * t ** 2 + S) ** 2 - 16 * m * m * n * n * t ** 2)
            if name == 'V':       # S = k^2
                X1, X2 = 2 * n * n * t ** 2, 2 * m * m * t ** 2
                c = [sqfree_ok(f(X1) / (F0 * F4)), sqfree_ok(f(X2) / (F8 * F4)), X2 * n * n == X1 * m * m]
            elif name == 'W':     # 2 S = (2k)^2
                X1, X2 = n * n * t ** 2, m * m * t ** 2
                c = [sqfree_ok(f(X1) / (F0 * F4)), sqfree_ok(f(X2) / (F8 * F4)), X2 * n * n == X1 * m * m]
            elif name in ('B+', 'B-'):
                k4 = pari(S) ** 2 / 4
                cc = n * n * k4
                X1, X2 = cc * t ** 2, cc / t ** 2
                c = [sqfree_ok(f(X1) / (F0 * LU)), sqfree_ok(f(X2) / (F8 * LU)), X1 * X2 == cc * cc]
            else:
                A = R['A']
                X1, X2 = A / (t ** 2 + 1), A * t ** 2 / (t ** 2 + 1)
                c = [sqfree_ok(f(X1) / (F0 * F4 * LU)), sqfree_ok(f(X2) / (F8 * F4 * LU)), X1 + X2 == A]
            tot += 1; good += all(c)
    print('C2 %-2s: the two abscissas and the relation at %d of %d (ratio, t)' % (name, good, tot))
    ok = ok and good == tot
# C3
print('C3 trend: route, pair, hhat(section)/log M, (B + U + rel)/log M, K')
for name in ROUTES:
    for (r, s) in ((12, 7), (120, 71), (1001, 500), (5001, 2000), (30001, 4)):
        R = RT.route(name, r, s)
        a2, a4, a6 = R['E']
        E = pari.ellinit([0, a2, 0, a4, a6]); P = P_of(R)
        hG = float(pari.ellheight(E, P)); bu = RT.BU(a2, a4, a6) + R['rel']
        print('C3 %-2s (%5d, %4d): %.3f  %.2f  K = %.3f' % (name, r, s, hG / log(r), bu / log(r), bu / (R['unit'] * hG)))
        ok = ok and bu / (R['unit'] * hG) < {'V': 16, 'W': 5, 'B+': 20, 'B-': 20, 'D': 20}[name]
# C4
good = tot = 0
for (r, s) in ((2, 1), (5, 2), (7, 4)):
    m, n = G.ratio(r, s, 'sq'); S = m * m + n * n
    for t in (pari(2), pari(3), pari(5) / 3):
        F0 = m * m + n * n * t ** 2; F8 = n * n + m * m * t ** 2; F4 = 2 * S * (t ** 2 + 1)
        X1, X2 = 2 * n * n * t ** 2, 2 * m * m * t ** 2
        cls1 = [X1 / 2, (X1 + 2 * m * m) / (2 * F0), (X1 + 2 * n * n) / F4]        # must all be squares (S a square)
        cls2 = [X2 / 2, (X2 + 2 * m * m) / F4, (X2 + 2 * n * n) / (2 * F8)]
        tot += 1; good += all(sqfree_ok(v) for v in cls1 + cls2)
print('C4 V: classes (2, 2 F0, F4) and (2, F4, 2 F8) at %d of %d (ratio, t)' % (good, tot))
ok = ok and good == tot
print('# matches' if ok else '# DIFFERS')
