# Round 12b, E: an exploration / finder record (PARI allowed; nothing rests on it). Written by an AI model, not read by a person.
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), '..'))
import sys, os, json, time, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'census_extended', 'fisher_pairings_rank_one_rows'))
import t11_lib as L
RI = L.RI
from math import gcd
_orig = RI.find_conic_point
def conic_point(d, a, c):
    try: return _orig(d, a, c)
    except AssertionError as ex:
        if 'N = 0' not in str(ex): raise
    import cypari2
    pari = cypari2.Pari()
    sol = pari.qfsolve(pari.matrix(3, 3, [2 * d, a, 0, a, 2 * c, 0, 0, 0, -2]))
    P = [int(x) for x in sol]
    Q = lambda u, v, w: d * u * u + a * u * v + c * v * v - w * w
    Bf = lambda P, D: 2 * d * P[0] * D[0] + a * (P[0] * D[1] + P[1] * D[0]) + 2 * c * P[1] * D[1] - 2 * P[2] * D[2]
    for D in [(1, 1, 1), (1, 0, 1), (0, 1, 1), (1, 2, 1), (2, 1, 1), (1, -1, 1), (1, 1, 2), (3, 1, 1)]:
        qd = Q(*D); bb = Bf(P, D)
        if qd == 0: continue
        R = [P[i] * qd - bb * D[i] for i in range(3)]
        g = gcd(gcd(R[0], R[1]), R[2]); R = [x // g for x in R]
        if R[2] != 0 and Q(*R) == 0:
            RI.HINTS.setdefault('conic', {})['conic %d %d %d' % (d, a, c)] = R
            return tuple(R)
    raise AssertionError('no conic point with N != 0')
RI.find_conic_point = conic_point
roots = [-25921, 0, 516961]
for k, e in enumerate(roots):
    o = [r for r in roots if r != e]
    a0 = 2 * e - o[0] - o[1]; b0 = (e - o[0]) * (e - o[1])
    a, b = -2 * a0, a0 * a0 - 4 * b0          # E' = E/<T>: y^2 = x(x^2 - 2 a0 x + a0^2 - 4 b0), its point T' = (0, 0)
    ap, bp = -2 * a, a * a - 4 * b            # = 4 a0, 16 b0: E again (scaled by 4)
    t0 = time.time()
    from fractions import Fraction as Fr
    from math import isqrt
    pts = []; ptsp = []
    if b > 0 and isqrt(b) ** 2 == b:            # points P with 2P = T' on E'
        s_ = isqrt(b)
        for x0 in (s_, -s_):
            y2 = x0 * (x0 * x0 + a * x0 + b)
            if y2 >= 0 and isqrt(y2) ** 2 == y2: pts.append((Fr(x0), Fr(isqrt(y2))))
    dsc = ap * ap - 4 * bp; r_ = isqrt(dsc); assert r_ * r_ == dsc
    for x0 in ((-ap + r_) // 2, (-ap - r_) // 2): ptsp.append((Fr(x0), Fr(0)))
    for P in pts: assert RI.on_curve([0, a, 0, b, 0], P)
    for P in ptsp: assert RI.on_curve([0, ap, 0, bp, 0], P)
    print('T = (%d, 0): a = %d, b = %d; a^2-4b = %d; pts %s ptsp %s' % (e, a, b, bp, pts, ptsp), flush=True)
    rb, rec = RI.rank_bound(a, b, pts, ptsp, say=print)
    print('  bound', rb, 'E open', rec['E']['open'], 'known', rec['E']['known'], "E' open", rec["E'"]['open'], 'known', rec["E'"]['known'],
          'log2', rec['E']['log2'], rec["E'"]['log2'], '|S|', len(rec['E']['selmer']), len(rec["E'"]['selmer']), '%.1f s' % (time.time() - t0), flush=True)
