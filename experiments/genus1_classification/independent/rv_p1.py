"""Written by an AI model (REV25-A), not read by a person.

REV25-A's own exact check of P1 (regularity on V~ of the nine tensors pp_1..pp_9 of new24_exact.json), by the
criterion of H1.md Prop. 1.2 (reviewed by REV25-A): pi^* eta is regular on V~ iff at the generic point of each of the
18 divisors Delta of Bl (nine cell lines, beta = 0, the eight exceptional lines E_p), with coordinates (t, s),
Delta = {t = 0}, eta = sum_K c_K dt^K ds^(24-K):   e * ord_t(c_K) + (e - 1) K >= 0 for all K   (e = 2; e = 1 on beta = 0).
No code of round 17, G1C or H1 was read; charts and formulas derived here:
  affine chart (x, y):  eta = sum_k A_k dx^k dy^(24-k) / D^12;
  chart Y = 1, (a, b) = (x/y, 1/y):  eta = b^-18 sum_k Ah_k(a, 1, b) (b da - a db)^k (-db)^(24-k) / Dh(a, 1, b)^12;
  chart X = 1, (a, b) = (y/x, 1/x):  eta = b^-18 sum_k Ah_k(1, a, b) (-db)^k (b da - a db)^(24-k) / Dh(1, a, b)^12;
  Ah_k(X, Y, W) = W^78 A_k(X/W, Y/W), Dh = (X^3 - X W^2)(Y^3 - Y W^2)((X+Y)^3 - 4(X+Y) W^2), (X : Y : W) = (x : y : 1).
Each line uses s as an indeterminate (exact orders at the generic point of Delta).
Output per tensor and divisor: min_K (e ord_t c_K + (e - 1) K); regular iff >= 0 everywhere.
Control (--control): the same with the denominator multiplied by f = x^3 - x (i.e. eta / f); prediction, by hand:
the value drops by e * ord_Delta(f): -2 on x = 0, +-1 and at the five affine E_p (all have x0 in {0, +-1}); 0 on the
y- and (x+y)-lines and at E_P1; +3 on beta = 0 (f has a pole of order 3, e = 1); +6 at E_P2 and E_P3.

Usage: python3 rv_p1.py TENSORFILE [names...] [--control] [--perturb]
"""
import sys
import time
from math import comb

from flint import fmpz_mpoly_ctx

sys.path.insert(0, __import__('os').path.dirname(__file__))
import rv_lower as RL   # noqa: E402

XY = fmpz_mpoly_ctx.get(('x', 'y'))
AB = fmpz_mpoly_ctx.get(('a', 'b'))
TS = fmpz_mpoly_ctx.get(('t', 's'))
x, y = XY.gens()
a, b = AB.gens()
t, s = TS.gens()
M = 24
HD = 78


def A_polys(Tq, nm, perturb=False):
    X3, Y3 = x ** 3 - x, y ** 3 - y
    out = {}
    for k in range(M + 1):
        p, q = 12 - k // 2, 12 - (M - k) // 2
        mons = dict(Tq[nm].get(k, {}))
        if perturb and k == 12:                       # control: coefficient of y^12 in Q_12 changed by 1
            mons[(0, 12)] = mons.get((0, 12), 0) + 1
        Q = XY.from_dict({(i, j): c for (i, j), c in mons.items()}) if mons else XY.from_dict({})
        out[k] = X3 ** p * Y3 ** q * Q
    return out


def homog(P, which):
    """P in Q[x, y] of total degree <= HD -> Ah(a, 1, b) (which = 'Y') or Ah(1, a, b) (which = 'X')"""
    d = {}
    for (i, j), c in P.to_dict().items():
        assert i + j <= HD
        key = (i, HD - i - j) if which == 'Y' else (j, HD - i - j)
        d[key] = d.get(key, 0) + int(c)
    return AB.from_dict(d)


def chart_data(A, chart):
    """F_J (polys in the chart's coordinates) and the denominator as a list of (poly, exponent)"""
    if chart == 'aff':
        F = {J: A[J] for J in range(M + 1)}
        D = (x ** 3 - x) * (y ** 3 - y) * ((x + y) ** 3 - 4 * (x + y))
        return F, [(D, 12)], XY
    Dh = ((a ** 3 - a * b ** 2) * (1 - b ** 2) * ((a + 1) ** 3 - 4 * (a + 1) * b ** 2)) if chart == 'Y' else \
         ((1 - b ** 2) * (a ** 3 - a * b ** 2) * ((1 + a) ** 3 - 4 * (1 + a) * b ** 2))
    Ah = {k: homog(A[k], chart) for k in range(M + 1)}
    F = {}
    for J in range(M + 1):
        acc = AB.from_dict({})
        for k in range(M + 1):
            if chart == 'Y' and k >= J:
                acc += Ah[k] * (comb(k, J) * (-1) ** (M - k)) * b ** J * (-a) ** (k - J)
            if chart == 'X' and k <= M - J:
                acc += Ah[k] * (comb(M - k, J) * (-1) ** k) * b ** J * (-a) ** (M - k - J)
        F[J] = acc
    return F, [(b, 18), (Dh, 12)], AB


def ord_t(P):
    d = P.to_dict()
    if not d:
        return None
    return min(e[0] for e in d)


def diff_t(P):
    return P.derivative('t')


def diff_s(P):
    return P.derivative('s')


DIVISORS = []
for k in (0, 1, -1):
    DIVISORS.append(('x=%d' % k, 'aff', (k + t, s), 2))
for k in (0, 1, -1):
    DIVISORS.append(('y=%d' % k, 'aff', (s, k + t), 2))
for k in (0, 2, -2):
    DIVISORS.append(('x+y=%d' % k, 'aff', (s, k - s + t), 2))
for (x0, y0) in ((0, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)):
    DIVISORS.append(('E(%d,%d)' % (x0, y0), 'aff', (x0 + t, y0 + t * s), 2))
DIVISORS.append(('beta=0', 'Y', (s, t), 1))
DIVISORS.append(('E_P1', 'Y', (t, t * s), 2))
DIVISORS.append(('E_P3', 'Y', (-1 + t, t * s), 2))
DIVISORS.append(('E_P2', 'X', (t, t * s), 2))


def value(A, div, control=False):
    name, chart, (phi, psi), e = div
    F, den, ctx = chart_data(A, chart)
    if control:
        f = (x ** 3 - x) if chart == 'aff' else ((a ** 3 - a * b ** 2) if chart == 'Y' else (1 - b ** 2))
        extra = [(f, 1)] + ([(b, -3)] if chart in ('Y', 'X') else [])     # x^3 - x = (a^3 - a b^2)/b^3 resp. (1 - b^2)/b^3
        den = den + extra
    sub = lambda P: P.compose(phi, psi, ctx=TS)
    ordden = sum(m * ord_t(sub(P)) for P, m in den)
    pt, ps_, qt, qs = diff_t(phi), diff_s(phi), diff_t(psi), diff_s(psi)
    Fc = {J: sub(F[J]) for J in range(M + 1)}
    best = None
    for K in range(M + 1):
        num = TS.from_dict({})
        for J in range(M + 1):
            if Fc[J].is_zero():
                continue
            co = TS.from_dict({})
            for i in range(max(0, K - (M - J)), min(J, K) + 1):
                co += comb(J, i) * comb(M - J, K - i) * pt ** i * ps_ ** (J - i) * qt ** (K - i) * qs ** (M - J - K + i)
            if not co.is_zero():
                num += Fc[J] * co
        o = ord_t(num)
        if o is None:
            continue
        v = e * (o - ordden) + (e - 1) * K
        best = v if best is None else min(best, v)
    return best


def main():
    args = [v for v in sys.argv[2:] if not v.startswith('--')]
    control = '--control' in sys.argv
    perturb = '--perturb' in sys.argv
    Tq = RL.load(sys.argv[1])
    names = args or RL.NAMES
    for nm in names:
        t0 = time.time()
        A = A_polys(Tq, nm, perturb)
        vals = [(d[0], value(A, d, control)) for d in DIVISORS]
        ok = all(v is not None and v >= 0 for _, v in vals)
        print('%s%s%s: %s  regular=%s  (%.0f s)' % (nm, ' [control eta/(x^3-x)]' if control else '',
                                                   ' [perturbed]' if perturb else '',
                                                   ' '.join('%s:%s' % kv for kv in vals), ok, time.time() - t0),
              flush=True)


if __name__ == '__main__':
    main()
