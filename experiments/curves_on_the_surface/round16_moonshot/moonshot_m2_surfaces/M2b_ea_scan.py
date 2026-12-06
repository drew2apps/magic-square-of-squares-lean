"""Written by an AI model, not read by a person.

M2b_ea_scan.py (follow-up): where is the Demjanenko-Manin route on E_a available?  Run from the repository root
(after M2_closure.py 120, whose output it reads for the list of pairs left by the rank-0 routes):

    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2b_ea_scan.py > .../M2b_ea_scan.txt

E_a(m, n): Y^2 = (X + c)(X + 2 S m^4)(X + 2 S n^4), c = 2 S m^2 n^2, S = m^2 + n^2 (experiments/census/ea_dm).  The
degenerate solution gives a rational point: square type (t = 1): (c, 2 c k^3); twice-square type (t = 0):
(0, 2 c m n k) (k^2 = S, resp. S/2).  The route needs rank E_a(Q) = 1.  For every pair (r, s) with r <= 120, and
for the twelve residual pairs with r <= 500, and for both ratios of the pair: the root number, PARI's proved
upper bound for the rank (ellrank, effort 0), and whether the degenerate point has infinite order (ellorder).
"available" = upper bound 1 and the degenerate point of infinite order (then the rank is exactly 1, proved).
Printed: counts, and the table for the pairs left by the rank-0 routes.  Needs cypari2 (stack 400 MB).
Deterministic.  About 3 minutes.
"""
import re
import sys
from math import gcd, isqrt
from pathlib import Path
import cypari2
HERE = Path(__file__).resolve().parent
pari = cypari2.Pari()
pari.allocatemem(400 * 10 ** 6, silent=True)
TWELVE = [(56, 5), (236, 55), (236, 95), (269, 100), (297, 32), (321, 64), (329, 16), (349, 116), (379, 108), (407, 126), (484, 105), (496, 79)]


def ea(m, n, typ):
    S = m * m + n * n; c = 2 * S * m * m * n * n
    e = [-c, -2 * S * m ** 4, -2 * S * n ** 4]
    E = pari.ellinit([0, -(e[0] + e[1] + e[2]), 0, e[0] * e[1] + e[0] * e[2] + e[1] * e[2], -e[0] * e[1] * e[2]])
    if typ == 'sq':
        k = isqrt(S); assert k * k == S
        P = [c, 2 * c * k ** 3]
    else:
        k = isqrt(S // 2); assert 2 * k * k == S
        P = [0, 2 * c * m * n * k]
    assert pari.ellisoncurve(E, P)
    inf = pari.ellorder(E, P) == 0
    Em = pari.ellinit(pari.ellminimalmodel(E))
    rk = pari.ellrank(Em)
    return int(pari.ellrootno(Em)), int(rk[1]), bool(inf)


def both(r, s):
    m, n = max(r * r - s * s, 2 * r * s), min(r * r - s * s, 2 * r * s)
    m2, n2 = r * r + 2 * r * s - s * s, abs(r * r - 2 * r * s - s * s)
    return (m, n), ea(m, n, 'sq'), (m2, n2), ea(m2, n2, 'tw')


def avail(x):
    return x[1] == 1 and x[2]


txt = (HERE / 'M2_closure_r120.txt').read_text()
none = [tuple(int(v) for v in g) for g in re.findall(r'\((\d+), (\d+), \d+\)', [l for l in txt.splitlines() if 'least upper bound' in l][0])]
left = sorted(set(none + [(56, 5)]))
assert len(left) == 25
tot = 0; a_sq = 0; a_tw = 0; a_any = 0; noninf = 0; wm_sq = 0; wm_tw = 0
table = {}
for r in range(2, 121):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0:
            continue
        R = both(r, s); tot += 1
        x, y = R[1], R[3]
        a_sq += avail(x); a_tw += avail(y); a_any += avail(x) or avail(y)
        noninf += (not x[2]) + (not y[2]); wm_sq += x[0] == -1; wm_tw += y[0] == -1
        if (r, s) in left:
            table[(r, s)] = R
print('# pairs with r <= 120: %d' % tot)
print('# degenerate point of finite order: %d of %d curves' % (noninf, 2 * tot))
print('# root number -1: square-type E_a %d, twice-square E_a %d' % (wm_sq, wm_tw))
print('# E_a route available (rank exactly 1): at the square-type ratio %d, at the twice-square ratio %d, at one of the two %d (%.1f%%)' % (a_sq, a_tw, a_any, 100.0 * a_any / tot))
print('# the 25 pairs with r <= 120 left by the rank-0 routes (M2_closure_r120.txt: 24 without a proved rank-0 route, and the residual pair (56, 5)):')
nleft = 0
for p in left:
    R = table[p]; ok_ = avail(R[1]) or avail(R[3]); nleft += ok_
    print('  (r, s) = %-10s %-16s w = %+d, rank <= %d | %-16s w = %+d, rank <= %d | E_a route %s' % (p, R[0], R[1][0], R[1][1], R[2], R[3][0], R[3][1], 'available' if ok_ else 'NOT available'))
print('# of these 25: E_a route available at %d' % nleft)
print('# the twelve residual pairs with r <= 500 (all 17 live routes have root number -1):')
n12 = 0
for p in TWELVE:
    R = both(*p); ok_ = avail(R[1]) or avail(R[3]); n12 += ok_
    print('  (r, s) = %-10s %-18s w = %+d, rank <= %d | %-18s w = %+d, rank <= %d | E_a route %s' % (p, R[0], R[1][0], R[1][1], R[2], R[3][0], R[3][1], 'available' if ok_ else 'NOT available'))
print('# of these 12: E_a route available at %d' % n12)
print('# matches' if noninf == 0 else '# DIFFERS')
