"""Written by an AI model (REV25-A), not read by a person.

REV25-A's own implementation (from the prose of G1E.md sec. 1, 4.1, 4.2, 5.2 only; no code of g1e, H1, REFG1E or
L3 read before this file was written) of the 13 lower bounds of Lemma LC on a line y = c1*x + c0 (c1, c0 rational),
and of Lemma D's degree data from the tensor file.

Conventions taken from the prose:
  tensor file: first line a note, then JSON; tensors[name][k]["i,j"] = coefficient of x^i y^j of Q_k;
  A_k = W_k Q_k, W_k = X^(12 - floor(k/2)) Y^(12 - floor((24-k)/2)), X = x^3 - x, Y = y^3 - y;
  N = sum_k A_k u^(24-k);  rows N, a = N_x + u N_y, b = N_u  (9 entries each, tensors pp_1..pp_9);
  C_0, C_1, C_2: 9x3 integer matrices from random.Random(20261202).randrange(-9, 10), order j, row, column;
  M_j = det((N; a; b) C_j), formal degrees 233 in x, 71 in u.
Local data at a special point s with fibre centres; the bound for R_0j is
  71 (cont_0 + cont_j) + sum over centres of 2 covol(conv(supp Mhat_0 u supp Mhat_j) + R_+^2)
(Lemmas R and E), 0 for a centre whose polygon does not meet both axes.

Usage:  python3 rv_lower.py TENSORFILE c1 c0 [OUT.json]     (c1, c0 as integers or fractions 'p/q')
        python3 rv_lower.py TENSORFILE --degrees             (Lemma D's degree data)
        python3 rv_lower.py TENSORFILE --minorvals c1 c0 xv uv (values of M_0, M_1, M_2 at a rational point)
"""
import json
import random
import sys
import time
from fractions import Fraction as Fr

import flint
from flint import fmpz_poly, fmpq_poly, fmpz_mpoly_ctx, fmpq

NAMES = ['pp_%d' % i for i in range(1, 10)]


def load(path):
    txt = open(path).read()
    first, rest = txt.split('\n', 1)
    assert first.startswith('Written by an AI model'), first
    d = json.loads(rest)
    T = {}
    for nm in NAMES:
        T[nm] = {int(k): {tuple(int(v) for v in ij.split(',')): int(c) for ij, c in mons.items()}
                 for k, mons in d['tensors'][nm].items()}
    return T


def cmats():
    rng = random.Random(20261202)
    return [[[rng.randrange(-9, 10) for _c in range(3)] for _r in range(9)] for _j in range(3)]


# ---------------------------------------------------------------- restriction to a line (fmpq_poly in x)
class Line:
    def __init__(self, c1, c0):
        self.c1, self.c0 = Fr(c1), Fr(c0)
        self.Ly = fmpq_poly([fmpq(self.c0.numerator, self.c0.denominator),
                             fmpq(self.c1.numerator, self.c1.denominator)])
        self.ypow = [fmpq_poly([1])]
        for _ in range(80):
            self.ypow.append(self.ypow[-1] * self.Ly)
        self.xp = fmpq_poly([0, 1])
        self.xpow = [fmpq_poly([1])]
        for _ in range(80):
            self.xpow.append(self.xpow[-1] * self.xp)

    def restrict(self, mons):
        """polynomial in x, y given as {(i, j): c} -> fmpq_poly in x on the line"""
        acc = fmpq_poly([])
        for (i, j), c in mons.items():
            acc += c * self.xpow[i] * self.ypow[j]
        return acc


def dx(mons):
    return {(i - 1, j): i * c for (i, j), c in mons.items() if i > 0}


def dy(mons):
    return {(i, j - 1): j * c for (i, j), c in mons.items() if j > 0}


def rows_on_line(T, ln):
    """for each tensor: lists N[m], a[m], b[m] (fmpq_poly in x), coefficient of u^m"""
    X = ln.xpow[3] - ln.xpow[1]
    Xd = 3 * ln.xpow[2] - 1
    Y = ln.ypow[3] - ln.ypow[1]
    Yd = 3 * ln.ypow[2] - 1          # dY/dy restricted
    out = []
    for nm in NAMES:
        Q = T[nm]
        A, Ax, Ay = {}, {}, {}
        for k in range(25):
            p, q = 12 - k // 2, 12 - (24 - k) // 2
            Wk = X ** p * Y ** q
            Wx = (p * X ** (p - 1) * Xd * Y ** q) if p > 0 else fmpq_poly([])
            Wy = (q * X ** p * Y ** (q - 1) * Yd) if q > 0 else fmpq_poly([])
            mons = Q.get(k, {})
            Qk, Qx, Qy = ln.restrict(mons), ln.restrict(dx(mons)), ln.restrict(dy(mons))
            A[k] = Wk * Qk
            Ax[k] = Wx * Qk + Wk * Qx
            Ay[k] = Wy * Qk + Wk * Qy
        z = fmpq_poly([])
        N = [A[24 - m] if 0 <= 24 - m <= 24 else z for m in range(26)]
        a = [(Ax[24 - m] if 0 <= 24 - m <= 24 else z) + (Ay[25 - m] if 0 <= 25 - m <= 24 else z) for m in range(26)]
        b = [((m + 1) * A[23 - m]) if 0 <= 23 - m <= 24 else z for m in range(26)]
        out.append((N, a, b))
    return out


def minors(T, ln):
    """M_0, M_1, M_2 as dicts u-power -> fmpq_poly in x"""
    R = rows_on_line(T, ln)
    # common denominator: clear it by working with fmpq_poly throughout (python-flint has no fmpq bivariate
    # product here that we trust more than our own), so: represent bivariate as list over u of fmpq_poly
    def bmul(P, Q):
        out = {}
        for i, p in P.items():
            if p == 0:
                continue
            for j, q in Q.items():
                if q == 0:
                    continue
                out[i + j] = out.get(i + j, fmpq_poly([])) + p * q
        return out

    def badd(P, Q, s=1):
        out = dict(P)
        for j, q in Q.items():
            out[j] = out.get(j, fmpq_poly([])) + s * q
        return out

    res = []
    for C in cmats():
        Mx = [[None] * 3 for _ in range(3)]
        for r in range(3):            # r = 0: N, 1: a, 2: b
            for col in range(3):
                ent = {}
                for i in range(9):
                    cij = C[i][col]
                    if cij == 0:
                        continue
                    vec = R[i][r]
                    for m, pm in enumerate(vec):
                        if pm != 0:
                            ent[m] = ent.get(m, fmpq_poly([])) + cij * pm
                Mx[r][col] = ent
        d = {}
        for (s0, s1, s2), sg in (((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1),
                                ((0, 2, 1), -1), ((1, 0, 2), -1), ((2, 1, 0), -1)):
            d = badd(d, bmul(bmul(Mx[0][s0], Mx[1][s1]), Mx[2][s2]), sg)
        d = {m: p for m, p in d.items() if p != 0}
        res.append(d)
    return res


# ---------------------------------------------------------------- local data
def ord_poly(p):
    """order at 0 of an fmpq_poly (None if zero)"""
    if p == 0:
        return None
    cs = p.coeffs()
    for i, c in enumerate(cs):
        if c != 0:
            return i
    return None


def shift_x(M, s):
    """M (dict u -> fmpq_poly in x), s rational: dict u -> fmpq_poly in e with x = s + e"""
    sh = fmpq_poly([fmpq(s.numerator, s.denominator), 1])
    return {m: p(sh) for m, p in M.items()}


def at_infinity(M, XDEG=233):
    """xi^XDEG M(1/xi, u) as dict u -> fmpq_poly in xi"""
    out = {}
    for m, p in M.items():
        cs = p.coeffs()
        assert len(cs) - 1 <= XDEG
        rev = [fmpq(0)] * (XDEG + 1)
        for a, c in enumerate(cs):
            rev[XDEG - a] = c
        out[m] = fmpq_poly(rev)
    return out


def content(H):
    return min(ord_poly(p) for p in H.values() if p != 0)


def divide_content(H, c):
    return {m: fmpq_poly(p.coeffs()[c:]) for m, p in H.items() if p != 0}


def binom_table(n):
    B = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        B[i][0] = 1
        for j in range(1, i + 1):
            B[i][j] = B[i - 1][j - 1] + B[i - 1][j]
    return B


BIN = binom_table(80)
UDEG = 71


def a_orders(H, centre):
    """H: dict u-power -> poly in e (content removed). centre: ('u', u0 rational) | ('uinf',) |
    ('curve', l0, l1) meaning t = u - l0 - l1*e.  Returns dict b -> min e-order of the t^b coefficient."""
    out = {}
    if centre[0] == 'uinf':
        for m, p in H.items():
            o = ord_poly(p)
            if o is not None:
                out[UDEG - m] = o
        return out
    if centre[0] == 'u':
        u0 = centre[1]
        q0 = fmpq(u0.numerator, u0.denominator)
        pw = [fmpq(1)]
        for _ in range(UDEG + 1):
            pw.append(pw[-1] * q0)
        for b in range(UDEG + 1):
            acc = fmpq_poly([])
            for i in range(b, UDEG + 1):
                p = H.get(i)
                if p is None or p == 0:
                    continue
                coef = BIN[i][b] * pw[i - b]
                if coef != 0:
                    acc += coef * p
            o = ord_poly(acc)
            if o is not None:
                out[b] = o
        return out
    if centre[0] == 'curve':
        l0, l1 = centre[1], centre[2]
        lin = fmpq_poly([fmpq(l0.numerator, l0.denominator), fmpq(l1.numerator, l1.denominator)])
        lp = [fmpq_poly([1])]
        for _ in range(UDEG + 1):
            lp.append(lp[-1] * lin)
        for b in range(UDEG + 1):
            acc = fmpq_poly([])
            for i in range(b, UDEG + 1):
                p = H.get(i)
                if p is None or p == 0:
                    continue
                acc += BIN[i][b] * p * lp[i - b]
            o = ord_poly(acc)
            if o is not None:
                out[b] = o
        return out
    raise ValueError(centre)


def lower_hull(pts):
    """pts: dict b -> a (min a per b). Return the vertices of the Newton polygon (compact edges of
    conv(points) + R_+^2) as a list of (a, b) from the point with a minimal (and b minimal among those)
    down to the point with b minimal (and a minimal among those)."""
    P = sorted((a, b) for b, a in pts.items())          # sort by a, then b
    # keep, for each a, the smallest b; then the staircase of points not dominated
    stair = []
    for a, b in P:
        if not stair or b < stair[-1][1]:
            stair.append((a, b))
    # lower convex hull of the staircase (monotone chain, b decreasing as a increases)
    hull = []
    for p in stair:
        while len(hull) >= 2:
            (a1, b1), (a2, b2) = hull[-2], hull[-1]
            # remove hull[-1] if it lies on or above the segment hull[-2] -> p
            if (a2 - a1) * (p[1] - b1) - (b2 - b1) * (p[0] - a1) <= 0:
                hull.pop()
            else:
                break
        hull.append(p)
    return hull


def two_covol(hull):
    """2 * area of the complement of the Newton polyhedron in the quadrant; 0 unless it meets both axes"""
    if not hull or hull[0][0] != 0 or hull[-1][1] != 0:
        return 0
    s = 0
    for (a1, b1), (a2, b2) in zip(hull, hull[1:]):
        s += (a2 - a1) * (b1 + b2)
    return s


def special_layout(c1, c0):
    """the 12 affine special points of y = c1 x + c0 with their centres, as in G1E.md sec. 4.1"""
    c1, c0 = Fr(c1), Fr(c0)
    pts = []
    for k in (0, 1, -1):
        pts.append(('x=%d' % k, Fr(k), [('uinf',)]))
    for k in (0, 1, -1):
        pts.append(('y=%d' % k, (Fr(k) - c0) / c1, [('u', Fr(0))]))
    for k in (0, 2, -2):
        s = (Fr(k) - c0) / (1 + c1)
        cs = [('u', Fr(-1))] + ([('u', Fr(1))] if k == 0 else [])
        pts.append(('x+y=%d' % k, s, cs))
    s = c0 / (1 - c1)                                   # alpha = 0: y = x
    pts.append(('alpha=0', s, [('u', Fr(1)), ('u', Fr(-1))]))
    s = (2 - c0) / (c1 - 1)                             # alpha = beta: y = x + 2
    pts.append(('alpha=beta', s, [('u', Fr(1)), ('u', (s + 2 - (-1)) / (s - 1))]))      # towards (1, -1)
    s = (-2 - c0) / (c1 - 1)                            # alpha = -beta: y = x - 2
    pts.append(('alpha=-beta', s, [('u', Fr(1)), ('u', (s - 2 - 1) / (s - (-1)))]))     # towards (-1, 1)
    return pts


def bounds(T, c1, c0, verbose=True):
    t0 = time.time()
    ln = Line(c1, c0)
    Ms = minors(T, ln)
    degs = [(max(p.degree() for p in M.values()), max(M)) for M in Ms]
    if verbose:
        print('minors: (x-degree, u-degree) =', degs, '%.1f s' % (time.time() - t0), flush=True)
    out = {}
    lay = special_layout(c1, c0)
    sp = [s for _, s, _ in lay]
    assert len(set(sp)) == 12, 'not in general position'
    for name, s, centres in lay + [('inf', None, [('curve', Fr(c1), Fr(c0))])]:
        Hs = [shift_x(M, s) for M in Ms] if s is not None else [at_infinity(M) for M in Ms]
        cont = [content(H) for H in Hs]
        Hh = [divide_content(H, c) for H, c in zip(Hs, cont)]
        cen = []
        for ce in centres:
            ords = [a_orders(H, ce) for H in Hh]
            chains = [lower_hull(o) for o in ords]
            cen.append({'centre': [str(v) for v in ce], 'chains': chains, 'ords': ords})
        lam = []
        for j in (1, 2):
            tot = 71 * (cont[0] + cont[j])
            for c in cen:
                un = {}
                for o in (c['ords'][0], c['ords'][j]):
                    for b, a in o.items():
                        un[b] = min(a, un.get(b, a))
                tot += two_covol(lower_hull(un))
            lam.append(tot)
        out[name] = {'s': str(s), 'content': cont, 'lambda': lam,
                     'centres': [{'centre': c['centre'], 'chains': c['chains'],
                                  'e': [two_covol(h) for h in c['chains']]} for c in cen]}
        if verbose:
            print('%-12s s=%-14s cont=%s chains=%s lambda=%s  (%.1f s)' % (
                name, s, cont, [c['chains'][0] for c in cen], lam, time.time() - t0), flush=True)
    total = sum(min(v['lambda']) for v in out.values())
    if verbose:
        print('SUM of min lower bounds:', total, '  time %.1f s' % (time.time() - t0))
    return out, total, degs


def degree_data(T):
    td, yd, xd = 0, 0, 0
    for nm in NAMES:
        for k, mons in T[nm].items():
            p, q = 12 - k // 2, 12 - (24 - k) // 2
            for (i, j) in mons:
                td = max(td, i + j + 3 * p + 3 * q)
                yd = max(yd, j + 3 * q)
                xd = max(xd, i + 3 * p)
    return td, xd, yd


if __name__ == '__main__':
    T = load(sys.argv[1])
    if sys.argv[2] == '--degrees':
        td, xd, yd = degree_data(T)
        print('A_k: total degree <=', td, ' x-degree <=', xd, ' y-degree <=', yd)
        sys.exit(0)
    if sys.argv[2] == '--minorvals':
        c1, c0, xv, uv = (Fr(v) for v in sys.argv[3:7])
        Ms = minors(T, Line(c1, c0))
        for j, M in enumerate(Ms):
            val = sum(Fr(str(p(fmpq(xv.numerator, xv.denominator)))) * uv ** m for m, p in M.items())
            print('M_%d(%s, %s) = %s' % (j, xv, uv, val))
        sys.exit(0)
    c1, c0 = Fr(sys.argv[2]), Fr(sys.argv[3])
    out, total, degs = bounds(T, c1, c0)
    if len(sys.argv) > 4:
        with open(sys.argv[4], 'w') as f:
            json.dump({'note': 'Written by a program of REV25-A (an AI model); not read by a person.',
                       'line': [str(c1), str(c0)], 'minor_degrees': degs, 'points': out, 'sum': total}, f,
                      default=str)
