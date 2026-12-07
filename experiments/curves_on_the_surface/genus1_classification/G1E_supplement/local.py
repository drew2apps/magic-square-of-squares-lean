"""Lower side of G1E (Computation 4.8 / Table 1), recomputed independently at a chosen integer slope.

For the line L_c: y = c(x - 2) + 5 and each special point s with its centres (Table 1 of the paper), computes the
exact content gamma_j of M_j at s, the exact support of hat M_j in local coordinates (e, t) at each centre, the
Newton chain of the union of the supports of hat M_0 and hat M_j, and
    lambda_j(s) = 71 (gamma_0 + gamma_j) + sum over centres of 2 covol.
Pure Python integers; see minors.py for the minors.
"""
import sys
import time
from fractions import Fraction as F

import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import minors as MN  # noqa: E402

DX, DU = 233, 71


def special_layout(c):
    """[(name, x0 or None for infinity, [centres])] for y = c(x-2)+5; centre None = infinity (t = 1/u)."""
    c = F(c)
    return [
        ('x=0', F(0), [None]),
        ('x=1', F(1), [None]),
        ('x=-1', F(-1), [None]),
        ('y=0', (2 * c - 5) / c, [F(0)]),
        ('y=1', (2 * c - 4) / c, [F(0)]),
        ('y=-1', (2 * c - 6) / c, [F(0)]),
        ('x+y=2', (2 * c - 3) / (c + 1), [F(-1)]),
        ('x+y=-2', (2 * c - 7) / (c + 1), [F(-1)]),
        ('x+y=0', (2 * c - 5) / (c + 1), [F(-1), F(1)]),
        ('a=0', (2 * c - 5) / (c - 1), [F(1), F(-1)]),
        ('a=b', (2 * c - 3) / (c - 1), [F(1), (5 * c - 6) / (c - 2)]),
        ('a=-b', (2 * c - 7) / (c - 1), [F(1), (c + 4) / (8 - 3 * c)]),
        ('b=0', None, ['curve']),
    ]


def to_rows(M):
    """dict {(a, i): c} -> list over u-power i of x-coefficient lists (length DX+1)."""
    rows = [[0] * (DX + 1) for _ in range(DU + 1)]
    for (a, i), c in M.items():
        rows[i][a] = c
    return rows


def shift_lin(coeffs, P, Q, n):
    """sum_a coeffs[a] Q^(n-a) (P + Q e)^a as a list in e (Horner)."""
    h = []
    for a in range(n, -1, -1):
        ca = coeffs[a] * Q ** (n - a) if a < len(coeffs) else 0
        # h = h * (P + Q e) + ca
        nh = [0] * (len(h) + 1)
        for k, v in enumerate(h):
            nh[k] += P * v
            nh[k + 1] += Q * v
        if not nh:
            nh = [0]
        nh[0] += ca
        h = nh
    return h


def local_affine(M, x0, u0):
    """Support {(e_exp, t_exp)} of Q^233 S^71 M(x0 + e, u0 + t) (t = 1/u if u0 is None)."""
    P, Q = x0.numerator, x0.denominator
    rows = to_rows(M)
    # x-shift for each u power: E[i][mu]
    E = [shift_lin(rows[i], P, Q, DX) for i in range(DU + 1)]
    supp = set()
    for mu in range(DX + 1):
        ucoef = [E[i][mu] if mu < len(E[i]) else 0 for i in range(DU + 1)]
        if not any(ucoef):
            continue
        if u0 is None:
            tco = [ucoef[DU - k] for k in range(DU + 1)]
        else:
            tco = shift_lin(ucoef, u0.numerator, u0.denominator, DU)
        for k, v in enumerate(tco):
            if v:
                supp.add((mu, k))
    return supp


def local_infinity(M, c1, c0):
    """Support of xi^233 M(1/xi, c1 + c0 xi + t) in (xi, t)."""
    rows = to_rows(M)
    # coefficient of xi^b u^i is m_{233-b, i}
    h = {}  # (xi_exp, t_exp) -> coeff, Horner in u
    for i in range(DU, -1, -1):
        nh = {}
        for (b, k), v in h.items():
            for key, w in (((b, k + 1), v), ((b, k), c1 * v), ((b + 1, k), c0 * v)):
                if w:
                    nh[key] = nh.get(key, 0) + w
        for a in range(DX + 1):
            v = rows[i][a]
            if v:
                key = (DX - a, 0)
                nh[key] = nh.get(key, 0) + v
        h = {kk: vv for kk, vv in nh.items() if vv}
    return set(h)


def chain(supp):
    """Vertices of the lower boundary of conv(supp) + R_{>=0}^2 from the t-axis side to the e-axis side,
    and 2*covol (requires the boundary to meet both axes)."""
    best = {}
    for e, t in supp:
        if e not in best or t < best[e]:
            best[e] = t
    pts = sorted(best.items())
    # keep only points with t strictly below all points to the left
    stair = []
    for e, t in pts:
        if not stair or t < stair[-1][1]:
            stair.append((e, t))
    # lower convex hull
    hull = []
    for p in stair:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            if (x2 - x1) * (p[1] - y1) - (y2 - y1) * (p[0] - x1) <= 0:
                hull.pop()
            else:
                break
        hull.append(p)
    meets = hull[0][0] == 0 and hull[-1][1] == 0
    cov2 = 0
    for (x1, y1), (x2, y2) in zip(hull, hull[1:]):
        cov2 += (x2 - x1) * (y1 + y2)
    return hull, cov2, meets


def analyse(Ms, c):
    c1, c0 = c, 5 - 2 * c
    res = []
    for name, x0, centres in special_layout(c):
        rec = {'name': name, 'centres': []}
        sups = []
        for M in Ms:
            per = []
            for u0 in centres:
                if u0 == 'curve':
                    per.append(local_infinity(M, c1, c0))
                else:
                    per.append(local_affine(M, x0, u0))
            sups.append(per)
        gam = []
        for j in range(3):
            g = min(e for e, t in sups[j][0])
            gam.append(g)
            for per in sups[j][1:]:
                assert min(e for e, t in per) == g
        rec['gamma'] = gam
        lam = []
        chains = []
        for j in (1, 2):
            tot = 71 * (gam[0] + gam[j])
            chj = []
            for ci in range(len(centres)):
                u = {(e - gam[0], t) for e, t in sups[0][ci]} | {(e - gam[j], t) for e, t in sups[j][ci]}
                h, cv, ok = chain(u)
                assert ok, (name, ci)
                tot += cv
                chj.append((h, cv))
            lam.append(tot)
            chains.append(chj)
        own = []
        for j in range(3):
            oj = []
            for ci in range(len(centres)):
                h, cv, ok = chain({(e - gam[j], t) for e, t in sups[j][ci]})
                oj.append(h)
            own.append(oj)
        rec['lambda'] = lam
        rec['own_chains'] = own
        rec['union_chains'] = chains
        res.append(rec)
    return res


if __name__ == '__main__':
    path = sys.argv[1]
    slopes = [int(s) for s in sys.argv[2:]] or [-2]
    names, T = MN.load_tensors(path)
    for c in slopes:
        t0 = time.time()
        Ms = MN.minors_on_line(T, c, 5 - 2 * c)
        res = analyse(Ms, c)
        tot = 0
        print(f'== slope c = {c}')
        for r in res:
            m = min(r['lambda'])
            tot += m
            ch = ' ; '.join(str(h) for h in r['own_chains'][0])
            same = all(r['own_chains'][j] == r['own_chains'][0] for j in range(3))
            print(f"{r['name']:7s} gamma={r['gamma']} lambda={r['lambda']} chains_equal={same} chain(M0)={ch}")
        print(f'sum of min lambda = {tot}   time {time.time() - t0:.0f}s', flush=True)
