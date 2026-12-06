"""Written by an AI model, not read by a person.

Task B (iii): ranks of E_mix, E_c1, E_c2 over Q at the exceptional ratios m : n = p^2 - q^2 : 2pq
(m^2 + n^2 a square), p <= 40, p > q >= 1 coprime of opposite parity.  The ratios with m^2 + n^2 twice a square are
the partners (m+n : m-n); E_mix at the partner is the same curve over Q (emix_rank.py, section 2), and the partner
exchanges E_c1 and E_c2 up to isomorphism (checked below), so the second type gives the same three curves.

For each ratio: PARI's ellrank bounds [lower, upper] (2-descent with the Cassels pairing; the upper bound is
unconditional, the lower bound comes from points found), with the generic points S_ij, T_ij(+-1) of emix_rank.py
supplied for E_mix, and the root number.  Nothing here is certified beyond PARI's own bounds.

Run from the repository root:  python3 -I experiments/exceptional_locus/xexc_curves/emix_exc_ranks.py
"""
import pathlib
import sys
from collections import Counter
from math import gcd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from xc_emix import pari, T, emix, quartics, Quartic, numrank   # noqa: E402

pari.setrand(1)
OK = True
PMAX = 40


def check(cond, msg):
    global OK
    print(('ok   ' if cond else 'FAIL ') + msg)
    if not cond:
        OK = False


def ec1(m, n):
    C = m * m + n * n
    return pari.ellinit([0, -(2 * C * (m - n)**2 + 2 * C * (m + n)**2), 0, 4 * C * C * (m * m - n * n)**2, 0])


def ec2(m, n):
    C = m * m + n * n
    return pari.ellinit([0, -(16 * C * n * n + 16 * C * m * m), 0, 256 * C * C * m * m * n * n, 0])


def mini(E):
    Em = pari.ellminimalmodel(E)
    return Em


def ainv(E):
    return [E[k] for k in range(5)]


# the partner exchanges the centre curves
sw = 0
tot = 0
for (m, n) in [(4, 3), (12, 5), (15, 8), (7, 2), (9, 4)]:
    tot += 1
    sw += int(ainv(mini(ec1(m + n, m - n))) == ainv(mini(ec2(m, n))) and ainv(mini(ec2(m + n, m - n))) == ainv(mini(ec1(m, n))))
check(sw == tot, 'E_c1 at (m+n, m-n) is E_c2 at (m, n) and conversely: %d of %d ratios' % (sw, tot))

rows = []
for p in range(2, PMAX + 1):
    for q in range(1, p):
        if (p - q) % 2 == 0 or gcd(p, q) != 1:
            continue
        m, n = p * p - q * q, 2 * p * q
        Emin = mini(emix(m, n))
        pts = []
        for nm, qq, t0 in quartics(m, n):
            Q = Quartic(qq, t0, Emin)
            pts.append(Q.point(t0, -Q.y0))
            for tv in (1, -1):
                pts.append(Q.point(tv, pari.sqrtint(pari.subst(qq, T, tv))))
        G = pari.ellheightmatrix(Emin, pts)
        span = numrank(G, len(pts))[0]
        r = pari.ellrank(Emin, 0, pts)
        lo, hi = int(r[0]), int(r[1])
        w = int(pari.ellrootno(Emin))
        r1 = pari.ellrank(mini(ec1(m, n)))
        r2 = pari.ellrank(mini(ec2(m, n)))
        rows.append((p, q, m, n, span, lo, hi, w, int(r1[0]), int(r1[1]), int(r2[0]), int(r2[1])))

N = len(rows)
print('## Ranks at the %d exceptional ratios with p <= %d' % (N, PMAX))
print('   columns: (p,q)  m:n  rank of the span of S, T | E_mix [lower, upper] root number | E_c1 [l, u] | E_c2 [l, u]')
for (p, q, m, n, span, lo, hi, w, a1, b1, a2, b2) in rows:
    print('   (%d,%d)  %d:%d  %d | [%d,%d] %+d | [%d,%d] | [%d,%d]' % (p, q, m, n, span, lo, hi, w, a1, b1, a2, b2))
print()
print('## Summary')
spans = Counter(r[4] for r in rows)
print('   rank of the span of the generic points S_ij, T_ij(+-1) in E_mix(Q): %s' % dict(sorted(spans.items())))
check(set(spans) == {3}, 'the generic points span rank 3 at every one of the %d ratios' % N)
bounds = Counter((r[5], r[6]) for r in rows)
print('   E_mix [lower, upper] -> count: %s' % dict(sorted(bounds.items())))
exact = Counter(r[5] for r in rows if r[5] == r[6])
print('   E_mix, rank determined (lower = upper): %d of %d; distribution: %s' % (sum(exact.values()), N, dict(sorted(exact.items()))))
print('   E_mix, minimum lower bound: %d; upper bound <= 3 (so rank = 3 exactly): %d of %d; lower bound >= 4: %d of %d; '
      'undetermined between 3 and more: %d' % (min(r[5] for r in rows), sum(1 for r in rows if r[6] <= 3), N,
                                             sum(1 for r in rows if r[5] >= 4), N,
                                             sum(1 for r in rows if r[5] <= 3 < r[6])))
par = Counter()
for r in rows:
    if r[5] == r[6]:
        par[r[5]] += 1
    elif r[6] - r[5] == 2 or (r[6] - r[5]) % 2 == 0:
        par['%d or more (parity %s)' % (r[5], 'ok' if (-1)**r[5] == r[7] else 'mismatch')] += 1
    else:
        par['[%d,%d]' % (r[5], r[6])] += 1
print('   E_mix, root number -1: %d, +1: %d; root number equal to (-1)^lower: %d of %d'
      % (sum(1 for r in rows if r[7] == -1), sum(1 for r in rows if r[7] == 1),
         sum(1 for r in rows if (-1)**r[5] == r[7]), N))
c1 = Counter((r[8], r[9]) for r in rows)
c2 = Counter((r[10], r[11]) for r in rows)
print('   E_c1 [lower, upper] -> count: %s' % dict(sorted(c1.items())))
print('   E_c2 [lower, upper] -> count: %s' % dict(sorted(c2.items())))
one1 = sum(1 for r in rows if r[9] <= 1)
one2 = sum(1 for r in rows if r[11] <= 1)
either = sum(1 for r in rows if r[9] <= 1 or r[11] <= 1)
print('   E_c1 of rank <= 1: %d of %d; E_c2 of rank <= 1: %d; at least one of them: %d; neither: %d'
      % (one1, N, one2, either, N - either))
extra = sum(1 for r in rows if r[6] <= 3 and not (r[9] <= 1 or r[11] <= 1))
print('   E_mix of rank <= 3 while E_c1 and E_c2 both have upper bound >= 2: %d of %d' % (extra, N))
anyc = sum(1 for r in rows if r[6] <= 3 or r[9] <= 1 or r[11] <= 1)
print('   at least one of: E_mix <= 3, E_c1 <= 1, E_c2 <= 1: %d of %d' % (anyc, N))
print('# matches' if OK else '# DIFFERS')
