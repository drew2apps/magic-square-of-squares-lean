"""Written by an AI model, not read by a person.

Independent test of regularity by direct expansion in charts (round 17, sub-agent g1x).  It does not use the
condition builder of ts_core.py: for a tensor eta = sum_k A_k dx^k dy^(m-k) / Den and a chart (t, s) -> (x, y)
of the plane or of its blow-up at a triple point, with s = s0 a number, it computes the coefficient of
dt^K ds^(m-K) as a rational function of t alone (univariate polynomials modulo p) and its order in t.
First-principles rule (z^2 = t on the cover): along a branch curve t = 0 (a cell line or an exceptional line)
    2 ord_t(c_K) + K + ord_t(prod_T l) >= 0,
and along the line at infinity (not a branch curve)  2 ord_t(c_K) + ord_t(prod_T l) >= 0,   for K = 0..m.
Charts (v the local parameter; "inf" means t = 1/v):
  x-line c: (c + t, s);  y-line c: (s, c + t);  z-line c: (s, c - s + t);
  affine triple point (x0,y0): chart 1 (x0 + t, y0 + t s), chart 2 (x0 + t s, y0 + t);
  line at infinity: (1/t, s/t);  E_P1: (s, 1/t);  E_P2: (1/t, s);  E_P3: (1/t, s - 1/t).
A tensor regular on V~ passes at every s0; a tensor that is not regular along one of the curves fails there for
all but finitely many s0.  Library; used by ts_new20_verify.py.
"""
from math import comb

import numpy as np

CS = (0, 1, -1)
ZS = (0, 2, -2)
AFF = [(0, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]


def pmul(a, b, p):
    return np.convolve(a, b) % p


def padd(a, b, p):
    n = max(len(a), len(b))
    out = np.zeros(n, dtype=np.int64)
    out[:len(a)] += a
    out[:len(b)] += b
    return out % p


def subst(Ak, al, be, ga, de, p):
    """coefficients in v of Ak(al + be v, ga + de v); Ak[a,b] = coefficient of x^a y^b."""
    n = Ak.shape[0] - 1
    Bin = np.zeros((n + 1, n + 1), dtype=np.int64)
    for b in range(n + 1):
        for j in range(b + 1):
            Bin[b, j] = comb(b, j) * pow(ga % p, b - j, p) * pow(de % p, j, p) % p
    Cy = (Ak % p) @ Bin % p
    res = np.zeros(2 * n + 2, dtype=np.int64)
    al, be = al % p, be % p
    for a in range(n, -1, -1):
        new = res * al % p
        new[1:] = (new[1:] + res[:-1] * be) % p
        new[:n + 1] = (new[:n + 1] + Cy[a]) % p
        res = new
    return res


def charts(s0, p):
    """list of (name, inf, branch, (al,be,ga,de), Xt, Xs, Yt, Ys)."""
    P = lambda *c: np.array([x % p for x in c], dtype=np.int64)
    out = []
    for c in CS:
        out.append(('line x=%d' % c, False, True, (c, 1, s0, 0), P(1), P(0), P(0), P(1)))
        out.append(('line y=%d' % c, False, True, (s0, 0, c, 1), P(0), P(1), P(1), P(0)))
    for c in ZS:
        out.append(('line x+y=%d' % c, False, True, (s0, 0, c - s0, 1), P(0), P(1), P(1), P(-1)))
    for (x0, y0) in AFF:
        out.append(('E(%d,%d) chart 1' % (x0, y0), False, True, (x0, 1, y0, s0), P(1), P(0), P(s0), P(0, 1)))
        out.append(('E(%d,%d) chart 2' % (x0, y0), False, True, (x0, s0, y0, 1), P(s0), P(0, 1), P(1), P(0)))
    out.append(('line at infinity', True, False, (0, 1, 0, s0), P(0, 0, -1), P(0), P(0, 0, -s0), P(0, 1)))
    out.append(('E_P1', True, True, (s0, 0, 0, 1), P(0), P(1), P(0, 0, -1), P(0)))
    out.append(('E_P2', True, True, (0, 1, s0, 0), P(0, 0, -1), P(0), P(0), P(1)))
    out.append(('E_P3', True, True, (0, 1, s0, -1), P(0, 0, -1), P(0), P(0, 0, 1), P(1)))
    return out


def order(poly, inf):
    nz = np.nonzero(poly)[0]
    if len(nz) == 0:
        return None
    return -int(nz[-1]) if inf else int(nz[0])


def line_orders(lines, ch, p):
    """sum over the given lines (kind, c, exponent) of exponent * ord_t(l) along the chart."""
    name, inf, branch, (al, be, ga, de), Xt, Xs, Yt, Ys = ch
    tot = 0
    for kind, c, e in lines:
        if kind == 'x':
            c0, c1 = al - c, be
        elif kind == 'y':
            c0, c1 = ga - c, de
        else:
            c0, c1 = al + ga - c, be + de
        c0, c1 = c0 % p, c1 % p
        if inf:
            o = -1 if c1 else 0
        else:
            assert c0 or c1
            o = 0 if c0 else 1
        tot += e * o
    return tot


def violations(m, A, den_lines, T_lines, s0, p):
    """A: (m+1, n+1, n+1) numerators; den_lines: [(kind, c, exponent)] of Den; T_lines: [(kind, c, 1)] of T.
    Returns (number of conditions tested, list of (chart name, K, value of the left side) with value < 0)."""
    bad, ntest = [], 0
    for ch in charts(s0, p):
        name, inf, branch, (al, be, ga, de), Xt, Xs, Yt, Ys = ch
        a = [subst(A[k], al, be, ga, de, p) for k in range(m + 1)]
        # powers of the two linear forms in (D, S) = (dt, ds): lists indexed by the exponent of D
        H = [[np.array([1], dtype=np.int64)]]
        G = [[np.array([1], dtype=np.int64)]]
        for (L, p0, p1) in ((H, Xt, Xs), (G, Yt, Ys)):
            for j in range(m):
                F = L[-1]
                new = []
                for K in range(len(F) + 1):
                    t = np.zeros(1, dtype=np.int64)
                    if K >= 1:
                        t = padd(t, pmul(F[K - 1], p0, p), p)
                    if K < len(F):
                        t = padd(t, pmul(F[K], p1, p), p)
                    new.append(t)
                L.append(new)
        num = [np.zeros(1, dtype=np.int64) for _ in range(m + 1)]
        for k in range(m + 1):
            if not a[k].any():
                continue
            for K1 in range(k + 1):
                if not H[k][K1].any():
                    continue
                ah = pmul(a[k], H[k][K1], p)
                for K2 in range(m - k + 1):
                    if G[m - k][K2].any():
                        num[K1 + K2] = padd(num[K1 + K2], pmul(ah, G[m - k][K2], p), p)
        oden = line_orders(den_lines, ch, p)
        oT = line_orders(T_lines, ch, p)
        for K in range(m + 1):
            o = order(num[K], inf)
            ntest += 1
            if o is None:
                continue
            val = 2 * (o - oden) + (K if branch else 0) + oT
            if val < 0:
                bad.append((name, K, val))
    return ntest, bad


def den_of(st):
    """the lists den_lines, T_lines of a ts_core.Setup."""
    den = [('x', c, st.PX[c]) for c in CS] + [('y', c, st.PY[c]) for c in CS] + [('z', c, st.PZ[c]) for c in ZS]
    T = [('x', c, 1) for c in CS if st.ex[c]] + [('y', c, 1) for c in CS if st.ey[c]] + \
        [('z', c, 1) for c in ZS if st.ez[c]]
    return den, T
