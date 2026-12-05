# Written by an AI model (h1), not read by a person.
"""H1 / item 1: regularity of rational symmetric tensors on V~ by test vectors on the cover.

Method (independent of round 17's ts_new24_exact.py and of G1C's check_more.py; no code shared):
  a rational symmetric m-tensor on P^2, given in the affine chart x = X/W, y = Y/W as
      eta = sum_k A_k(x, y) dx^k dy^(m-k) / prod_l l(x, y)^(n_l)          (l affine-linear),
  is written projectively:
      eta = W^(sum n - dA - 2m) * sum_k A_k^h(X,Y,W) P^k Q^(m-k) / prod_l l^h(X,Y,W)^(n_l),
      P = W dX - X dW,  Q = W dY - Y dW,  A_k^h = W^dA A_k(X/W, Y/W),  l^h = W l(X/W, Y/W).
  A chart is a polynomial map (t, s) -> (X, Y, W) that is a local isomorphism onto the plane (or onto the blow-up
  Bl_p P^2) at the generic point of a divisor Delta = {t = 0}, and the ramification index e of V~ over Delta
  (2 over the nine cell lines and the eight exceptional lines, 1 over the line at infinity).  We substitute
  t = z^e and evaluate eta on the 25 tangent vectors v = a d/dz + b d/ds, (a : b) distinct in P^1(Q).  Each value
  eta(v) is a rational function of (z, s); its z-adic order over Q(s) (s generic) is computed exactly.
  ord_Delta(eta) := min over the 25 vectors.  (Vandermonde: this equals min_K of the z-orders of the
  coefficients of dz^K ds^(m-K), i.e. min_K (e ord_t(c_K) + (e-1) K) for eta = sum c_K dt^K ds^(m-K).)
  eta is regular on V~ iff ord_Delta(eta) >= 0 for the 18 divisors (9 cell lines, line at infinity, 8 exceptional
  lines of the blow-up at the 8 triple points); see H1.md sec. 1 for the proof.

Arithmetic: python-flint (fmpz_mpoly for the substitutions, fmpz_poly with Kronecker packing z^j s^i -> T^(jB+i)
for truncated products).  Everything is over Z; nothing is reduced modulo a prime.
"""
import json
import random
from flint import fmpz_mpoly_ctx, fmpz_poly

CXY = fmpz_mpoly_ctx.get(('x', 'y'), 'lex')
C3 = fmpz_mpoly_ctx.get(('X', 'Y', 'W'), 'lex')
CTS = fmpz_mpoly_ctx.get(('t', 's'), 'lex')
CZS = fmpz_mpoly_ctx.get(('z', 's'), 'lex')
x, y = CXY.gens()
X3, Y3, W3 = C3.gens()
t_, s_ = CTS.gens()
z_, sz_ = CZS.gens()

# the nine cell lines in the chart x = (E - alpha)/beta, y = (E + alpha)/beta, as (a, b, c): a x + b y + c
CELL = [(1, 0, 0), (1, 0, -1), (1, 0, 1), (0, 1, 0), (0, 1, -1), (0, 1, 1), (1, 1, 0), (1, 1, -2), (1, 1, 2)]
AFF_TRIPLE = [(0, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]
TESTVECS = [(1, 0)] + [(i, 1) for i in range(-12, 12)]          # 25 distinct points of P^1(Q)


class Tensor:
    """eta = sum_k A[k] dx^k dy^(m-k) / prod (a x + b y + c)^n  for (a, b, c, n) in den."""

    def __init__(self, name, m, A, den):
        self.name, self.m, self.A, self.den = name, m, A, den
        self.dA = max(a.total_degree() for a in A if not a.is_zero())
        self.Ah = [homog(a, self.dA) for a in A]

    def wexp(self):
        return sum(n for (_, _, _, n) in self.den) - self.dA - 2 * self.m


def homog(f, d):
    out = {}
    for (i, j), c in f.to_dict().items():
        out[(i, j, d - i - j)] = c
    return C3.from_dict(out) if out else C3.from_dict({})


def load_new24(path):
    """Own parser of new24_exact.json: returns dict name -> list of 25 fmpz_mpoly A_k in (x, y)."""
    txt = open(path).read()
    head, body = txt.split('\n', 1)
    assert head.startswith('Written by an AI model')
    d = json.loads(body)
    out = {}
    X = x ** 3 - x
    Y = y ** 3 - y
    for nm, T in d['tensors'].items():
        A = []
        for k in range(25):
            q = {}
            for key, c in T.get(str(k), {}).items():
                i, j = (int(v) for v in key.split(','))
                q[(i, j)] = int(c)
            Qk = CXY.from_dict(q) if q else CXY.from_dict({})
            Wk = X ** (12 - k // 2) * Y ** (12 - (24 - k) // 2)
            A.append(Wk * Qk)
        out[nm] = A
    return out


def ord_z_zs(f):
    """z-adic order over Q(s) of a non-zero polynomial in Z[z, s] (CZS); None for 0."""
    if f.is_zero():
        return None
    return min(mon[0] for mon in f.monoms())


def to_zs(f_ts, e):
    """substitute t = z^e into a polynomial of CTS."""
    return CZS.from_dict({(e * a, b): c for (a, b), c in f_ts.to_dict().items()})


class Chart:
    def __init__(self, name, kind, e, Xts, Yts, Wts, seed=None):
        self.name, self.kind, self.e, self.seed = name, kind, e, seed
        self.Xts, self.Yts, self.Wts = Xts, Yts, Wts
        self.Xz, self.Yz, self.Wz = to_zs(Xts, e), to_zs(Yts, e), to_zs(Wts, e)
        for f in (Xts, Yts, Wts):
            assert f.is_zero() or max((mm[1] for mm in f.monoms()), default=0) <= 1   # s-degree <= 1

    def ord_line(self, a, b, c):
        """z-order of l^h(phi) for l = a x + b y + c."""
        return ord_z_zs(a * self.Xz + b * self.Yz + c * self.Wz)


def lin(rng, lo=-9, hi=9):
    while True:
        r = rng.randint(lo, hi)
        if r != 0:
            return r


def make_charts(seed):
    """one chart for each of the 18 divisors, random parameters from the seed."""
    rng = random.Random(seed)
    charts = []

    def gpair():
        while True:
            r1, r2, r3, r4 = lin(rng), lin(rng), lin(rng), lin(rng)
            if r1 * r4 - r2 * r3 != 0:
                return r1 + r2 * s_, r3 + r4 * s_
    one = CTS.from_dict({(0, 0): 1})
    for (a, b, c) in CELL:
        d = (b, -a)                       # direction of the line
        while True:
            w = (lin(rng), lin(rng))
            if a * w[0] + b * w[1] != 0:
                break
        r = lin(rng)
        if b == 0:          # a x + c = 0 -> x = -c/a, a = 1
            P0 = (-c, r)
        elif a == 0:
            P0 = (r, -c)
        else:               # x + y + c = 0
            P0 = (r, -c - r)
        Xt = P0[0] + d[0] * s_ + w[0] * t_
        Yt = P0[1] + d[1] * s_ + w[1] * t_
        charts.append(Chart('line %s' % lname(a, b, c), 'line', 2, Xt, Yt, one))
    g1, g2 = gpair()
    charts.append(Chart('line at infinity', 'inf', 1, g1, g2, t_ + 0 * s_))
    for (x0, y0) in AFF_TRIPLE:
        g1, g2 = gpair()
        charts.append(Chart('E(%d,%d)' % (x0, y0), 'exc', 2, x0 + t_ * g1, y0 + t_ * g2, one))
    g1, g2 = gpair()
    charts.append(Chart('E_P1 (0:1:0)', 'exc', 2, t_ * g1, one, t_ * g2))
    g1, g2 = gpair()
    charts.append(Chart('E_P2 (1:0:0)', 'exc', 2, one, t_ * g1, t_ * g2))
    g1, g2 = gpair()
    charts.append(Chart('E_P3 (1:-1:0)', 'exc', 2, one, -1 + t_ * g1, t_ * g2))
    for c in charts:
        c.seed = seed
    return charts


def lname(a, b, c):
    if b == 0:
        return 'x=%d' % (-c)
    if a == 0:
        return 'y=%d' % (-c)
    return 'x+y=%d' % (-c)


class Packer:
    """z^j s^i -> T^(j*B + i), truncated at z-degree < N."""

    def __init__(self, B, N):
        self.B, self.N = B, N
        self.L = B * N

    def pack_zs(self, f):
        co = [0] * self.L
        for (j, i), c in f.to_dict().items():
            assert i < self.B, (i, self.B)
            if j < self.N:
                co[j * self.B + i] = int(c)
        return fmpz_poly(co)

    def pack_ts(self, f, e):
        co = [0] * self.L
        for (a, i), c in f.to_dict().items():
            j = e * a
            assert i < self.B
            if j < self.N:
                co[j * self.B + i] = int(c)
        return fmpz_poly(co)

    def mul(self, f, g):
        return f.mul_low(g, self.L)

    def ord(self, f):
        """first z-block with a non-zero coefficient, or None if all < N vanish."""
        if f.is_zero():
            return None
        co = f.coeffs()
        for idx, c in enumerate(co):
            if c != 0:
                return idx // self.B
        return None


def chart_data(ch, m, B, N):
    """packed P(v)^k Q(v)^(m-k), k = 0..m, for each test vector v."""
    pk = Packer(B, N)
    dXz, dXs = ch.Xz.derivative('z'), ch.Xz.derivative('s')
    dYz, dYs = ch.Yz.derivative('z'), ch.Yz.derivative('s')
    dWz, dWs = ch.Wz.derivative('z'), ch.Wz.derivative('s')
    out = []
    for (a, b) in TESTVECS:
        dX = a * dXz + b * dXs
        dY = a * dYz + b * dYs
        dW = a * dWz + b * dWs
        P = ch.Wz * dX - ch.Xz * dW
        Q = ch.Wz * dY - ch.Yz * dW
        Pp, Qp = pk.pack_zs(P), pk.pack_zs(Q)
        Ppow, Qpow = [pk.pack_zs(CZS.from_dict({(0, 0): 1}))], [pk.pack_zs(CZS.from_dict({(0, 0): 1}))]
        for _ in range(m):
            Ppow.append(pk.mul(Ppow[-1], Pp))
            Qpow.append(pk.mul(Qpow[-1], Qp))
        out.append([pk.mul(Ppow[k], Qpow[m - k]) for k in range(m + 1)])
    return out


def threshold(T, ch):
    """T(chart) such that ord_z eta(v) = ord_z S - T, S = sum_k A_k^h(phi) P^k Q^(m-k)."""
    tw = ord_z_zs(ch.Wz)
    th = -T.wexp() * tw
    for (a, b, c, n) in T.den:
        th += n * ch.ord_line(a, b, c)
    return th


def ord_tensor(T, ch, margin=10, cache=None):
    """returns (ord_Delta(eta), list of per-vector orders); ord is a lower bound 'margin' if all vanish."""
    th = threshold(T, ch)
    N = max(th + margin, 1)
    B = T.dA + 2 * T.m + 1
    key = (ch.seed, ch.name, T.m, B, N)
    if cache is not None and key in cache:
        cd = cache[key]
    else:
        cd = chart_data(ch, T.m, B, N)
        if cache is not None:
            cache[key] = cd
    pk = Packer(B, N)
    Aph = []
    for k in range(T.m + 1):
        if T.Ah[k].is_zero():
            Aph.append(None)
            continue
        comp = T.Ah[k].compose(ch.Xts, ch.Yts, ch.Wts, ctx=CTS)
        Aph.append(pk.pack_ts(comp, ch.e))
    per = []
    for iv in range(len(TESTVECS)):
        S = fmpz_poly([])
        for k in range(T.m + 1):
            if Aph[k] is None:
                continue
            S += pk.mul(Aph[k], cd[iv][k])
        o = pk.ord(S)
        per.append(None if o is None else int(o) - int(th))
    vals = [p for p in per if p is not None]
    if len(vals) < len(per) and (not vals or min(vals) >= margin):
        return ('>=%d' % margin, per)
    return (min(vals) if vals else '>=%d' % margin, per)
