"""Written by an AI model (g1e), not read by a person.

Library for G1E: the rank locus of the regular degree-24 tensors over a line of the plane.

Conventions (as round 17, CONTRACTED_LOCUS.md and new24_exact.json):
  chart x = (E - alpha)/beta, y = (E + alpha)/beta; cell lines x = 0, +-1; y = 0, +-1; x + y = 0, +-2
  (x + y = 0 is the centre line E = 0); alpha = 0 is x = y, alpha = +-beta is y = x +- 2, beta = 0 is the line at
  infinity.
  eta = sum_k A_k dx^k dy^(24-k) / D^12, A_k = W_k Q_k, W_k = X^(12 - k//2) Y^(12 - (24-k)//2),
  X = x^3 - x, Y = y^3 - y, D = X Y ((x+y)^3 - 4(x+y)).
  N(x, y, u) = sum_k A_k u^(24-k)  (eta = N dx^24 / D^12, u = dy/dx), a = N_x + u N_y, b = N_u.
  Z = {rank (N; a; b) <= 2} (closure; u = infinity through the formal u-degree 71 of the minors, G1Z-1).

Everything here is exact over Z (python-flint fmpz_poly / fmpz_mpoly) unless a function name ends in _modp.
"""
import json
import os

import flint

HERE = os.path.dirname(os.path.abspath(__file__))
TENSORS = '/home/claude/conductor/ref082/experiments/research-pairing/round17/round17_tensor_scan/new24_exact.json'

# exponents of X and Y in W_k
ALPHA = [12 - k // 2 for k in range(25)]
BETA = [12 - (24 - k) // 2 for k in range(25)]


def load_raw(path=TENSORS):
    with open(path) as fh:
        first = fh.readline()
        assert first.startswith('Written by an AI model'), first
        data = json.loads(fh.read())
    return data['tensors']


def tensor_names(which='pp', path=TENSORS):
    data = load_raw(path)
    if which == 'pp':
        return sorted(n for n in data if n.startswith('pp'))
    if which == 'ppmm':
        return sorted(n for n in data if n.startswith('pp')) + sorted(n for n in data if n.startswith('mm'))
    return [n for n in which.split(',')]


class Tensors:
    """The integer polynomials Q_k(x, y) of a list of tensors, as dicts {(a, b): int}."""

    def __init__(self, which='pp', path=TENSORS):
        data = load_raw(path)
        self.names = tensor_names(which, path)
        self.Q = []
        for n in self.names:
            qk = []
            for k in range(25):
                d = {}
                for key, c in data[n][str(k)].items():
                    a, b = map(int, key.split(','))
                    if int(c):
                        d[(a, b)] = int(c)
                qk.append(d)
            self.Q.append(qk)
        self.nt = len(self.names)


# ---------------------------------------------------------------- exact restriction to a line y = c1 x + c0
def _poly_pow_cache(base, n):
    out = [flint.fmpz_poly([1])]
    for _ in range(n):
        out.append(out[-1] * base)
    return out


def restrict_line(T, c1, c0):
    """Exact restriction to the line y = c1 x + c0 (c1, c0 integers).
    Returns lists A[i][k], Ax[i][k], Ay[i][k] of fmpz_poly in x: A_k, dA_k/dx, dA_k/dy evaluated on the line."""
    X = flint.fmpz_poly([0, -1, 0, 1])
    yl = flint.fmpz_poly([c0, c1])
    Yl = yl * yl * yl - yl
    dX = flint.fmpz_poly([-1, 0, 3])
    dYl = 3 * yl * yl - 1
    ypow = _poly_pow_cache(yl, 45)
    Xp = _poly_pow_cache(X, 13)
    Yp = _poly_pow_cache(Yl, 13)
    A, Ax, Ay = [], [], []
    for i in range(T.nt):
        Ai, Axi, Ayi = [], [], []
        for k in range(25):
            q = T.Q[i][k]
            # Q, Q_x, Q_y on the line
            byb = {}
            for (a, b), c in q.items():
                byb.setdefault(b, {})[a] = c
            Qv = flint.fmpz_poly([])
            Qx = flint.fmpz_poly([])
            Qy = flint.fmpz_poly([])
            for b, dd in byb.items():
                ma = max(dd)
                coeffs = [0] * (ma + 1)
                for a, c in dd.items():
                    coeffs[a] = c
                pa = flint.fmpz_poly(coeffs)
                Qv += pa * ypow[b]
                Qx += pa.derivative() * ypow[b]
                if b:
                    Qy += b * pa * ypow[b - 1]
            al, be = ALPHA[k], BETA[k]
            W = Xp[al] * Yp[be]
            Wx = (al * Xp[al - 1] * dX * Yp[be]) if al else flint.fmpz_poly([])
            Wy = (be * Yp[be - 1] * dYl * Xp[al]) if be else flint.fmpz_poly([])
            Ai.append(W * Qv)
            Axi.append(Wx * Qv + W * Qx)
            Ayi.append(Wy * Qv + W * Qy)
        A.append(Ai)
        Ax.append(Axi)
        Ay.append(Ayi)
    return A, Ax, Ay


def rows_on_line(T, c1, c0):
    """Rows N, a, b as dicts {u_power: fmpz_poly in x}, one per tensor (exact)."""
    A, Ax, Ay = restrict_line(T, c1, c0)
    N, a, b = [], [], []
    for i in range(T.nt):
        Ni, ai, bi = {}, {}, {}
        for k in range(25):
            e = 24 - k
            Ni[e] = Ni.get(e, flint.fmpz_poly([])) + A[i][k]
            ai[e] = ai.get(e, flint.fmpz_poly([])) + Ax[i][k]
            ai[e + 1] = ai.get(e + 1, flint.fmpz_poly([])) + Ay[i][k]
            if e:
                bi[e - 1] = bi.get(e - 1, flint.fmpz_poly([])) + e * A[i][k]
        N.append(Ni)
        a.append(ai)
        b.append(bi)
    return N, a, b


# ---------------------------------------------------------------- bivariate (x, u) polynomials
CTX = flint.fmpz_mpoly_ctx.get(('x', 'u'), 'lex')


def to_mpoly(d):
    """{u_power: fmpz_poly(x)} -> fmpz_mpoly in (x, u)."""
    terms = {}
    for e, p in d.items():
        for a, c in enumerate(p.coeffs()):
            if c:
                terms[(a, e)] = terms.get((a, e), 0) + int(c)
    return CTX.from_dict(terms) if terms else CTX.from_dict({})


def minors_combos(rows, Cs):
    """rows = (N, a, b): lists over tensors of fmpz_mpoly. Cs: list of integer matrices (nt x 3).
    Returns [det((N; a; b) . C) for C in Cs] as fmpz_mpoly (exact)."""
    out = []
    nt = len(rows[0])
    for C in Cs:
        G = [[None] * 3 for _ in range(3)]
        for r in range(3):
            for c in range(3):
                s = CTX.from_dict({})
                for i in range(nt):
                    if C[i][c]:
                        s += C[i][c] * rows[r][i]
                G[r][c] = s
        d = (G[0][0] * (G[1][1] * G[2][2] - G[1][2] * G[2][1])
             - G[0][1] * (G[1][0] * G[2][2] - G[1][2] * G[2][0])
             + G[0][2] * (G[1][0] * G[2][1] - G[1][1] * G[2][0]))
        out.append(d)
    return out


def special_points(c1, c0):
    """The affine special points of y = c1 x + c0 as exact fractions x0 (dict name -> Fraction).  A special line
    parallel to L (or equal to it) has no affine point on L and is omitted."""
    from fractions import Fraction as F
    sp = {}

    def put(name, num, den):
        if den != 0:
            sp[name] = F(num, den)
    for c in (0, 1, -1):
        put('x=%d' % c, c, 1)
        put('y=%d' % c, c - c0, c1)
    for c in (0, 2, -2):
        put('x+y=%d' % c, c - c0, 1 + c1)
    put('alpha=0', c0, 1 - c1)
    put('alpha=beta', 2 - c0, c1 - 1)
    put('alpha=-beta', -2 - c0, c1 - 1)
    return sp


# ---------------------------------------------------------------- exact local Newton bounds
DEGX = 233   # formal x-degree of the minors (3 * 78 - 1)
DEGU = 71    # formal u-degree of the minors (G1Z-1: the coefficient of u^72 vanishes identically)
LCTX = flint.fmpz_mpoly_ctx.get(('e', 't'), 'lex')


def local_support(M, pt, centre):
    """Exact support of M (fmpz_mpoly in x, u) in local coordinates at a point of the slice.
    pt: ('aff', Fraction s) -> eps = x - s;  ('inf',) -> xi = 1/x (x-degree homogenised to DEGX).
    centre: ('u', Fraction u0) -> tau = u - u0;  ('uinf',) -> tau = 1/u (u-degree homogenised to DEGU);
            ('curve', l0, l1) -> tau = u - l0 - l1*xi (integers; only with pt = ('inf',)).
    Returns the set of exponents (a, b) of eps^a tau^b with non-zero coefficient (exact over Z: the local
    expansion is computed up to non-zero constant rescalings of eps and tau, which do not change supports)."""
    d = M.to_dict()
    e, t = LCTX.gens()
    one = LCTX.from_dict({(0, 0): 1})
    terms = {}
    if pt[0] == 'aff':
        s = pt[1]
        n, dd = s.numerator, s.denominator
    for (a, i), c in d.items():
        c = int(c)
        if pt[0] == 'aff':
            c *= dd ** (DEGX - a)          # dd^DEGX * M((n + e)/dd, .)
            ea = a                          # power of (n + e)
        else:
            ea = DEGX - a                   # xi^(DEGX - a)
        if centre[0] == 'u':
            q, r = centre[1].numerator, centre[1].denominator
            c *= r ** (DEGU - i)            # r^DEGU * M(., (q + t)/r)
            ui = i
        elif centre[0] == 'uinf':
            ui = DEGU - i                   # t^(DEGU - i)
        else:
            ui = i
        terms[(ea, ui)] = terms.get((ea, ui), 0) + c
    P = LCTX.from_dict(terms)
    if pt[0] == 'aff':
        X = LCTX.from_dict({(0, 0): n, (1, 0): 1})
    else:
        X = e
    if centre[0] == 'u':
        U = LCTX.from_dict({(0, 0): q, (0, 1): 1})
    elif centre[0] == 'uinf':
        U = t
    else:
        l0, l1 = centre[1], centre[2]
        U = LCTX.from_dict({(0, 0): l0, (1, 0): l1, (0, 1): 1})
    Q = P.compose(X, U)
    return set(Q.to_dict().keys())


def newton_e(support):
    """2 * covolume of the Newton polyhedron conv(support) + R_{>=0}^2 (= e(J) of the monomial ideal J generated
    by the support), exact integer; None if the polyhedron does not meet both axes (J not m-primary)."""
    if not any(b == 0 for a, b in support) or not any(a == 0 for a, b in support):
        return None, None
    best = {}
    for a, b in support:
        if a not in best or b < best[a]:
            best[a] = b
    pts = sorted(best.items())
    hull = []
    for q in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            if (x2 - x1) * (q[1] - y1) - (y2 - y1) * (q[0] - x1) <= 0:
                hull.pop()
            else:
                break
        hull.append(q)
    chain = []
    for q in hull:
        chain.append(q)
        if q[1] == 0:
            break
    area2 = 0
    for (x1, y1), (x2, y2) in zip(chain, chain[1:]):
        area2 += (x2 - x1) * (y1 + y2)
    return area2, chain


# ---------------------------------------------------------------- resultants modulo p (evaluation / interpolation)
def coeff_array_modp(M, p):
    import numpy as np
    C = np.zeros((DEGU + 1, DEGX + 1), dtype=np.int64)
    for (a, i), c in M.to_dict().items():
        assert a <= DEGX and i <= DEGU, (a, i)
        C[i, a] = int(c) % p
    return C


def _res_formal(F, G, p):
    """Res_{71,71}(F, G) for nmod_poly F, G of formal degree DEGU (Sylvester determinant, F first)."""
    dF, dG = F.degree(), G.degree()
    if dF < DEGU and dG < DEGU:
        return 0
    if dF < 0 or dG < 0:
        return 0
    r = int(F.resultant(G))
    if dF < DEGU:
        k = DEGU - dF
        gl = int(G.coeffs()[-1])
        r = r * pow(gl, k, p) % p
        if k % 2:
            r = (-r) % p
    elif dG < DEGU:
        k = DEGU - dG
        fl = int(F.coeffs()[-1])
        r = r * pow(fl, k, p) % p
    return r


def interp_consecutive(vals, p):
    """The polynomial of degree < len(vals) over F_p with values vals at x = 0, 1, ..., T-1 (Lagrange, subproduct
    tree)."""
    T = len(vals)
    fact = [1] * T
    for i in range(1, T):
        fact[i] = fact[i - 1] * i % p
    nodes = []
    for i in range(T):
        w = fact[i] * fact[T - 1 - i] % p
        if (T - 1 - i) % 2:
            w = (-w) % p
        nodes.append((flint.nmod_poly([vals[i] * pow(w, -1, p) % p], p), flint.nmod_poly([(-i) % p, 1], p)))
    while len(nodes) > 1:
        nxt = []
        for j in range(0, len(nodes) - 1, 2):
            (nl, pl), (nr, pr) = nodes[j], nodes[j + 1]
            nxt.append((nl * pr + nr * pl, pl * pr))
        if len(nodes) % 2:
            nxt.append(nodes[-1])
        nodes = nxt
    return nodes[0][0]


def resultants_modp(Ms, p, pairs=((0, 1), (0, 2)), chunk=2048, check_points=3, seed=0):
    """R_ij(x) = Res_u^(71,71)(M_i, M_j) mod p as nmod_poly in x (formal degree 2*71*233), by evaluation at
    x = 0..T-1 (T = 2*71*233 + 1) and interpolation; checked against direct resultants at check_points random
    further points.  Returns dict pair -> nmod_poly."""
    import numpy as np
    import random as _r
    D = 2 * DEGU * DEGX
    T = D + 1
    Cs = np.stack([coeff_array_modp(M, p) for M in Ms])          # (m, 72, 234)
    vals = {pr: [0] * T for pr in pairs}

    def evalM(xs):
        acc = np.zeros(Cs.shape[:2] + (len(xs),), dtype=np.int64)
        for a in range(DEGX, -1, -1):
            acc = (acc * xs[None, None, :] + Cs[:, :, a:a + 1]) % p
        return acc                                                   # (m, 72, L)

    for s in range(0, T, chunk):
        xs = np.arange(s, min(T, s + chunk), dtype=np.int64)
        V = evalM(xs)
        for t in range(len(xs)):
            polys = [flint.nmod_poly([int(v) for v in V[j, :, t]], p) for j in range(len(Ms))]
            for (i, j) in pairs:
                vals[(i, j)][s + t] = _res_formal(polys[i], polys[j], p)
    out = {pr: interp_consecutive(vals[pr], p) for pr in pairs}
    rr = _r.Random(seed)
    for _ in range(check_points):
        x0 = rr.randrange(T, p)
        V = evalM(np.array([x0], dtype=np.int64))
        polys = [flint.nmod_poly([int(v) for v in V[j, :, 0]], p) for j in range(len(Ms))]
        for (i, j) in pairs:
            assert _res_formal(polys[i], polys[j], p) == int(out[(i, j)](x0)), 'interpolation check failed'
    return out


# ---------------------------------------------------------------- faster exact local supports (univariate)
def ucoeff_polys(M):
    """M (fmpz_mpoly in x, u) -> list of DEGU+1 fmpz_poly in x (coefficient of u^i)."""
    by = {}
    for (a, i), c in M.to_dict().items():
        by.setdefault(i, {})[a] = int(c)
    out = []
    for i in range(DEGU + 1):
        dd = by.get(i, {})
        co = [0] * (max(dd) + 1) if dd else []
        for a, c in dd.items():
            co[a] = c
        out.append(flint.fmpz_poly(co))
    return out


def shift_x(mi, pt):
    """mi: list of fmpz_poly m_i(x).  Returns list over i of lists of ints q[i][a] = coefficient of eps^a u^i of
    dd^DEGX * M((n + eps)/dd, u) (affine point n/dd), or of xi^a u^i of xi^DEGX * M(1/xi, u) (pt = ('inf',))."""
    out = []
    for m in mi:
        co = [int(c) for c in m.coeffs()]
        if pt[0] == 'inf':
            co = co + [0] * (DEGX + 1 - len(co))
            out.append(co[::-1])
            continue
        n, dd = pt[1].numerator, pt[1].denominator
        sc = [c * dd ** (DEGX - a) for a, c in enumerate(co)]
        out.append([int(c) for c in flint.fmpz_poly(sc)(flint.fmpz_poly([n, 1])).coeffs()])
    return out


def support_at(qx, centre):
    """qx from shift_x; centre ('u', Fraction) / ('uinf',).  Exact support {(a, b)} in (eps, tau)."""
    amax = max((len(r) for r in qx), default=0)
    sup = set()
    for a in range(amax):
        col = [(qx[i][a] if a < len(qx[i]) else 0) for i in range(DEGU + 1)]
        if not any(col):
            continue
        if centre[0] == 'uinf':
            for b, c in enumerate(col[::-1]):
                if c:
                    sup.add((a, b))
            continue
        q, r = centre[1].numerator, centre[1].denominator
        sc = [c * r ** (DEGU - i) for i, c in enumerate(col)]
        for b, c in enumerate(flint.fmpz_poly(sc)(flint.fmpz_poly([q, 1])).coeffs()):
            if c:
                sup.add((a, b))
    return sup


# ---------------------------------------------------------------- faster variants (same results; used by v2 runs)
XU = flint.fmpz_mpoly_ctx.get(('x', 'u'), 'lex')


def shift_x2(M, pt):
    """Same output as shift_x(ucoeff_polys(M), pt), computed with one fmpz_mpoly composition."""
    d = M.to_dict()
    if pt[0] == 'inf':
        out = [[0] * (DEGX + 1) for _ in range(DEGU + 1)]
        for (a, i), c in d.items():
            out[i][DEGX - a] = int(c)
        return out
    n, dd = pt[1].numerator, pt[1].denominator
    pw = [1] * (DEGX + 1)
    for k in range(1, DEGX + 1):
        pw[k] = pw[k - 1] * dd
    terms = {(a, i): int(c) * pw[DEGX - a] for (a, i), c in d.items()}
    P = XU.from_dict(terms)
    x, u = XU.gens()
    Q = P.compose(XU.from_dict({(0, 0): n, (1, 0): 1}), u)
    out = [[] for _ in range(DEGU + 1)]
    for (a, i), c in Q.to_dict().items():
        row = out[i]
        if len(row) <= a:
            row.extend([0] * (a + 1 - len(row)))
        row[a] = int(c)
    return out


def support_curve_inf(qx, l0, l1):
    """Support of M in (xi, tau), tau = u - l0 - l1*xi, from qx = shift_x(., ('inf',)) (exact)."""
    amax = max(len(r) for r in qx)
    # step 1: u = l0 + tau'  (column by column in xi)
    G = [[0] * amax for _ in range(DEGU + 1)]                # G[b][a]: xi^a tau'^b
    for a in range(amax):
        col = [(qx[i][a] if a < len(qx[i]) else 0) for i in range(DEGU + 1)]
        if not any(col):
            continue
        for b, c in enumerate(flint.fmpz_poly(col)(flint.fmpz_poly([l0, 1])).coeffs()):
            G[b][a] = int(c)
    g = [flint.fmpz_poly(G[b]) for b in range(DEGU + 1)]
    # step 2: tau' = tau + l1*xi:  h_k(xi) = sum_{b>=k} binom(b,k) l1^(b-k) xi^(b-k) g_b(xi)
    from math import comb
    sup = set()
    for k in range(DEGU + 1):
        h = flint.fmpz_poly([])
        for b in range(k, DEGU + 1):
            if g[b].is_zero():
                continue
            h += comb(b, k) * l1 ** (b - k) * g[b] * flint.fmpz_poly([0] * (b - k) + [1])
        for a, c in enumerate(h.coeffs()):
            if c:
                sup.add((a, k))
    return sup
