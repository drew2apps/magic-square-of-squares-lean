"""Written by an AI model, not read by a person.

check_common.py -- reviewer's own engine (sub-agent g1xcheck, round 17).  It shares no code with ts_core.py,
ts_direct.py or ts_new20_exact.py.  PARI through cypari2; exact over Q, or modulo a prime when the numerators are
given as t_INTMOD.

A symmetric m-tensor on an affine chart (x, y) is  sum_k N[k] dx^k dy^(m-k) / prod_i l_i^(e_i), l_i affine-linear.
Routines:
  chg          exact change of chart by a projective map (x, y) = (L1/L3, L2/L3);
  line_orders  pull-back to honest local coordinates (w, s), w^2 = f, at the general point of the line f = 0
               (or (f, s) for a line that is not a branch line): order in w of every coefficient of dw^j ds^(m-j);
  node_orders  pull-back to the chart (z, h) of the minimal resolution of the node over a triple point:
               the three lines there are A, B, A + B (after scaling);  A = z1^2, B = z2^2, A + B = z3^2 with
               z1 = xi1^2 - xi2^2, z2 = 2 xi1 xi2, z3 = xi1^2 + xi2^2  (the cone z3^2 = z1^2 + z2^2 = C^2/(+-1));
               resolution chart z = xi1^2, h = xi2/xi1:  A = z^2 (1 - h^2)^2,  B = 4 z^2 h^2.
               Order in z of every coefficient of dz^j dh^(m-j), h an indeterminate.
A tensor is regular at the general point of the curve iff all these orders are >= 0.
"""
import cypari2

pari = cypari2.Pari()
pari.allocatemem(1500 * 10**6, silent=True)
# variables, created in a fixed order
x, y, T, D, z, h, w, s, Z = [pari(v) for v in ['x', 'y', 'T', 'D', 'z', 'h', 'w', 's', 'Z']]
XX, YY = pari('XX'), pari('YY')
INF = 10**9


def sub2(P, a, b):
    """P(x, y) -> P(a, b)."""
    return pari.subst(pari.subst(pari.subst(pari.subst(P, x, XX), y, YY), XX, a), YY, b)


def lin(l):
    """coefficients (c0, cx, cy) of an affine-linear form."""
    cx = pari.polcoef(l, 1, x)
    cy = pari.polcoef(l, 1, y)
    c0 = sub2(l, 0, 0)
    assert l - (c0 + cx * x + cy * y) == 0
    return c0, cx, cy


def val(P, v, maxdeg=None):
    """order of the polynomial P in the variable v (INF for 0)."""
    if P == 0:
        return INF
    d = pari.poldegree(P, v)
    for i in range(int(d) + 1):
        if pari.polcoef(P, i, v) != 0:
            return i
    raise AssertionError


def prop(la, lb):
    """the constant r with la = r*lb for affine-linear forms, or None."""
    a, b = lin(la), lin(lb)
    if a[0] * b[1] - a[1] * b[0] != 0 or a[0] * b[2] - a[2] * b[0] != 0 or a[1] * b[2] - a[2] * b[1] != 0:
        return None
    for u, v in zip(a, b):
        if v != 0:
            return u / v
    return None


class Tensor:
    def __init__(self, m, N, lines, orig=None):
        self.m = m
        self.N = list(N)                    # N[k]: coefficient of dx^k dy^(m-k)
        self.lines = [[l, int(e)] for l, e in lines]
        self.orig = orig if orig is not None else [x, y, pari(1)]   # original (X : Y : W), x0 = X/W, y0 = Y/W

    def F(self):
        return sum((self.N[k] * D**k for k in range(self.m + 1)), pari(0))

    def copy(self):
        return Tensor(self.m, self.N, self.lines, list(self.orig))

    def normalise(self):
        for le in self.lines:
            l, e = le
            c0, cx, cy = lin(l)
            if e < 0:
                self.N = [n * l**(-e) for n in self.N]
                le[1] = 0
                continue
            while le[1] > 0:
                if cx != 0:
                    ok = all(pari.subst(n, x, -(c0 + cy * y) / cx) == 0 for n in self.N)
                else:
                    ok = all(pari.subst(n, y, -(c0 + cx * x) / cy) == 0 for n in self.N)
                if not ok:
                    break
                self.N = [pari.divrem(n, l, x if cx != 0 else y)[0] for n in self.N]
                le[1] -= 1
        self.lines = [le for le in self.lines if le[1] != 0]
        return self

    def mul(self, other):
        assert all(a - b == 0 for a, b in zip(self.orig, other.orig))
        F = self.F() * other.F()
        m = self.m + other.m
        lines = [[l, e] for l, e in self.lines]
        for l, e in other.lines:
            for le in lines:
                r = prop(le[0], l)
                if r is not None:
                    le[1] += e
                    F = F * r**e      # l^e = le0^e / r^e  ->  1/l^e = r^e / le0^e
                    break
            else:
                lines.append([l, e])
        return Tensor(m, [pari.polcoef(F, k, D) for k in range(m + 1)], lines, list(self.orig))

    def power(self, n):
        t = self
        for _ in range(n - 1):
            t = t.mul(self)
        return t

    def add(self, other, c=1):
        """self + c*other; both must have the same line list (same order, same exponents)."""
        assert self.m == other.m and len(self.lines) == len(other.lines)
        for (l1, e1), (l2, e2) in zip(self.lines, other.lines):
            assert l1 - l2 == 0 and e1 == e2
        return Tensor(self.m, [a + c * b for a, b in zip(self.N, other.N)], self.lines, list(self.orig))

    def common_den(self, lines):
        """rewrite with the given list of (line, exponent) as denominator (must dominate the own one)."""
        N = list(self.N)
        mine = [[l, e] for l, e in self.lines]
        for l, e in lines:
            e0 = 0
            for le in mine:
                r = prop(le[0], l)
                if le[1] is not None and r is not None:
                    e0 = le[1]
                    # 1/le0^e0 = 1/(r l)^e0
                    N = [n / r**e0 for n in N]
                    le[1] = None
                    break
            assert e0 <= e
            N = [n * l**(e - e0) for n in N]
        assert all(le[1] is None for le in mine)
        return Tensor(self.m, N, lines, list(self.orig))


def chg(t, L1, L2, L3):
    """new chart (x, y) with old (x, y) = (L1/L3, L2/L3); L_i affine-linear in the new x, y."""
    m = t.m
    # degree of homogenisation
    dN = 0
    for n in t.N:
        if n != 0:
            dN = max(dN, int(pari.poldegree(sub2(n, T * x, T * y), T)))
    A1, A2, A3 = [pari.subst(pari.subst(L, x, XX), y, YY) for L in (L1, L2, L3)]
    dd = lambda L: (pari.deriv(L, XX), pari.deriv(L, YY))
    a1, a2, a3 = dd(A1), dd(A2), dd(A3)
    P1 = A3 * (a1[0] * D + a1[1]) - A1 * (a3[0] * D + a3[1])
    P2 = A3 * (a2[0] * D + a2[1]) - A2 * (a3[0] * D + a3[1])
    P1p = [pari(1)]
    P2p = [pari(1)]
    for _ in range(m):
        P1p.append(P1p[-1] * P1)
        P2p.append(P2p[-1] * P2)
    A3p = [pari(1)]
    for _ in range(dN):
        A3p.append(A3p[-1] * A3)
    F = pari(0)
    for k in range(m + 1):
        if t.N[k] == 0:
            continue
        q = pari.subst(pari.subst(pari.subst(pari.subst(t.N[k], x, XX * 0 + pari('U1')), y, pari('U2')), pari('U1'), T * A1), pari('U2'), T * A2)
        Nh = pari(0)
        for j in range(int(pari.poldegree(q, T)) + 1):
            cj = pari.polcoef(q, j, T)
            if cj != 0:
                Nh = Nh + cj * A3p[dN - j]
        F = F + Nh * P1p[k] * P2p[m - k]
    back = lambda P: pari.subst(pari.subst(P, XX, x), YY, y)
    N = [back(pari.polcoef(F, k, D)) for k in range(m + 1)]
    lines = []
    esum = 0
    for l, e in t.lines:
        c0, cx, cy = lin(l)
        lh = back(c0 * A3 + cx * A1 + cy * A2)
        esum += e
        if pari.poldegree(lh, x) <= 0 and pari.poldegree(lh, y) <= 0:
            N = [n / lh**e for n in N]
            continue
        lines.append([lh, e])
    e3 = 2 * m + dN - esum
    l3 = back(A3)
    if pari.poldegree(l3, x) <= 0 and pari.poldegree(l3, y) <= 0:
        N = [n / l3**e3 for n in N]
    else:
        lines.append([l3, e3])
    orig = []
    for O in t.orig:
        c0, cx, cy = lin(O)
        orig.append(back(c0 * A3 + cx * A1 + cy * A2))
    return Tensor(m, N, lines, orig).normalise()


def orig_point(t, pt):
    """the point pt = (x0, y0) of the chart of t as (E : alpha : beta), primitive integers up to sign."""
    X, Y, W = [sub2(O, pt[0], pt[1]) for O in t.orig]
    v = [X + Y, Y - X, 2 * W]
    den = pari.denominator(pari.vector(3, v))
    v = [c * den for c in v]
    g = pari.content(pari.vector(3, v))
    v = [int(c / g) for c in v]
    for c in v:
        if c != 0:
            if c < 0:
                v = [-q for q in v]
            break
    return tuple(v)


def line_orders(t, f, sfun, branch=True):
    """orders in w (w^2 = f; or w = f if not branch) of the coefficients of dw^j ds^(m-j), j = 0..m."""
    m = t.m
    f0, fx, fy = lin(f)
    s0, sx, sy = lin(sfun)
    det = fx * sy - fy * sx
    assert det != 0
    fv = w * w if branch else w
    # f = f0 + fx x + fy y = fv ; s = s0 + sx x + sy y
    X = (sy * (fv - f0) - fy * (s - s0)) / det
    Y = (-sx * (fv - f0) + fx * (s - s0)) / det
    dX = pari.deriv(X, w) * D + pari.deriv(X, s)
    dY = pari.deriv(Y, w) * D + pari.deriv(Y, s)
    dXp, dYp = [pari(1)], [pari(1)]
    for _ in range(m):
        dXp.append(dXp[-1] * dX)
        dYp.append(dYp[-1] * dY)
    G = pari(0)
    for k in range(m + 1):
        if t.N[k] != 0:
            G = G + sub2(t.N[k], X, Y) * dXp[k] * dYp[m - k]
    vden = 0
    for l, e in t.lines:
        vden += e * val(sub2(l, X, Y), w)
    return [val(pari.polcoef(G, j, D), w) - vden if pari.polcoef(G, j, D) != 0 else INF for j in range(m + 1)]


def triple_points(t):
    """affine points of the chart lying on >= 3 of the lines of t (all lines of the list, whatever the exponent)."""
    ls = [lin(l) for l, e in t.lines]
    pts = {}
    for i in range(len(ls)):
        for j in range(i + 1, len(ls)):
            a, b = ls[i], ls[j]
            det = a[1] * b[2] - a[2] * b[1]
            if det == 0:
                continue
            px = (-a[0] * b[2] + a[2] * b[0]) / det
            py = (-a[1] * b[0] + a[0] * b[1]) / det
            key = (str(px), str(py))
            pts.setdefault(key, [px, py, set()])[2].update([i, j])
    return [(v[0], v[1], sorted(v[2])) for v in pts.values() if len(v[2]) >= 3]


def node_orders(t, pt, idx, rot=0, TR=24, check_param=True, want_polar=False):
    """orders in z of the coefficients of dz^j dh^(m-j) (j = 0..m) of the pull-back of t to the chart (z, h) of the
    minimal resolution of the node over the triple point pt = (x0, y0); idx: indices of the three lines through it.
    rot chooses which two of the three lines play A and B.  Entries (order, exact) with exact False meaning
    'at least' (truncation at total degree TR)."""
    m = t.m
    x0, y0 = pt[0], pt[1]
    i1, i2, i3 = [idx[(r + rot) % 3] for r in range(3)]
    l1, l2, l3 = [lin(t.lines[i][0]) for i in (i1, i2, i3)]
    # l3 = lam l1 + mu l2 (as linear forms vanishing at pt): solve on the linear parts
    det = l1[1] * l2[2] - l1[2] * l2[1]
    lam = (l3[1] * l2[2] - l3[2] * l2[1]) / det
    mu = (l1[1] * l3[2] - l1[2] * l3[1]) / det
    # A = lam*l1, B = mu*l2;  x - x0, y - y0 in terms of A, B
    a11, a12, a21, a22 = lam * l1[1], lam * l1[2], mu * l2[1], mu * l2[2]
    dd = a11 * a22 - a12 * a21
    aA = (1 - h * h)**2
    bB = 4 * h * h
    p = (a22 * aA - a12 * bB) / dd          # x - x0 = Z p(h)
    q = (-a21 * aA + a11 * bB) / dd         # y - y0 = Z q(h),  Z = z^2
    if check_param:
        Xz, Yz = x0 + z * z * p, y0 + z * z * q
        e1, e2, e3 = [sub2(t.lines[i][0], Xz, Yz) for i in (i1, i2, i3)]
        assert e1 - z * z * aA / lam * lam == 0 or e1 * lam - z * z * aA == 0
        assert e1 * lam - z * z * aA == 0 and e2 * mu - 4 * z * z * h * h == 0 and e3 - z * z * (1 + h * h)**2 == 0
    dp, dq = pari.deriv(p, h), pari.deriv(q, h)
    # dx = 2 z p dz + z^2 p' dh = z (2 p D + z p'),  D = dz/dh ;  coefficient of D^j in z^m (2pD + z p')^k (2qD + z q')^(m-k)
    # is z^(2m-j) c_kj(h) with c_kj the coefficient of D^j in (2pD + p')^k (2qD + q')^(m-k)
    u1, u2 = 2 * p * D + dp, 2 * q * D + dq
    U1, U2 = [pari(1)], [pari(1)]
    for _ in range(m):
        U1.append(U1[-1] * u1)
        U2.append(U2[-1] * u2)
    Tj = [pari(0)] * (m + 1)
    for k in range(m + 1):
        if t.N[k] == 0:
            continue
        qT = sub2(t.N[k], x0 + T * x, y0 + T * y)
        S = pari(0)
        for d in range(min(TR, int(pari.poldegree(qT, T)) + 1)):
            Hd = pari.polcoef(qT, d, T)
            if Hd != 0:
                S = S + sub2(Hd, p, q) * Z**d
        R = U1[k] * U2[m - k]
        for j in range(m + 1):
            Tj[j] = Tj[j] + S * pari.polcoef(R, j, D)
    vden = 0
    Xz, Yz = x0 + z * z * p, y0 + z * z * q
    for l, e in t.lines:
        vden += e * val(sub2(l, Xz, Yz), z)
    if want_polar:
        # the coefficients (polynomials in h) of the terms of negative order in z: all must vanish for regularity
        pol = []
        for j in range(m + 1):
            d = 0
            while 2 * m - j + 2 * d - vden < 0:
                assert d < TR
                pol.append(pari.polcoef(Tj[j], d, Z))
                d += 1
        return pol
    out = []
    for j in range(m + 1):
        if Tj[j] == 0:
            out.append((2 * m - j + 2 * TR - vden, False))
        else:
            out.append((2 * m - j + 2 * val(Tj[j], Z) - vden, True))
    return out


def node_brute(t, pt, idx, h0, rot=0):
    """the same orders with no use of the structure: h = h0 + (a rational number) and D' = dh, full substitution
    of x = x0 + z^2 p(h), y = y0 + z^2 q(h) with h replaced by h0 + hh, expansion to first order in hh avoided:
    we keep h symbolic only in the differentials (p', q' evaluated at h0).  Univariate in z."""
    m = t.m
    x0, y0 = pt[0], pt[1]
    i1, i2, i3 = [idx[(r + rot) % 3] for r in range(3)]
    l1, l2, l3 = [lin(t.lines[i][0]) for i in (i1, i2, i3)]
    det = l1[1] * l2[2] - l1[2] * l2[1]
    lam = (l3[1] * l2[2] - l3[2] * l2[1]) / det
    mu = (l1[1] * l3[2] - l1[2] * l3[1]) / det
    a11, a12, a21, a22 = lam * l1[1], lam * l1[2], mu * l2[1], mu * l2[2]
    dd = a11 * a22 - a12 * a21
    aA = (1 - h * h)**2
    bB = 4 * h * h
    X = x0 + z * z * (a22 * aA - a12 * bB) / dd
    Y = y0 + z * z * (-a21 * aA + a11 * bB) / dd
    dX = pari.deriv(X, z) * D + pari.deriv(X, h)
    dY = pari.deriv(Y, z) * D + pari.deriv(Y, h)
    ev = lambda P: pari.subst(P, h, h0)
    X, Y, dX, dY = ev(X), ev(Y), ev(dX), ev(dY)
    G = pari(0)
    for k in range(m + 1):
        if t.N[k] != 0:
            G = G + sub2(t.N[k], X, Y) * dX**k * dY**(m - k)
    vden = 0
    for l, e in t.lines:
        vden += e * val(sub2(l, X, Y), z)
    return [val(pari.polcoef(G, j, D), z) - vden if pari.polcoef(G, j, D) != 0 else INF for j in range(m + 1)]


def chart0_lines(e):
    ls = []
    for c in (-1, 0, 1):
        ls.append([x - c, e])
    for c in (-1, 0, 1):
        ls.append([y - c, e])
    for c in (-1, 0, 1):
        ls.append([x + y - 2 * c, e])
    return ls


def load_json_tensor(path, key, mod=None):
    import json
    with open(path) as fh:
        fh.readline()
        d = json.loads(fh.read())[key]
    m = len(d) - 1
    N = []
    for k in range(m + 1):
        terms = d[str(k)]
        sstr = '+'.join('(%d)*x^%d*y^%d' % (c, int(ab.split(',')[0]), int(ab.split(',')[1])) for ab, c in terms.items())
        P = pari(sstr if sstr else '0')
        if mod:
            P = P * pari('Mod(1,%d)' % mod)
        N.append(P)
    return Tensor(m, N, chart0_lines(m // 2))


def omega_ab(which):
    """omega_4 (which = 4) or omega_3^2 (which = 6) of MOONSHOT_M3 section 10.4, in the chart a = alpha/E, b = beta/E
    (named x, y here), D = da/db."""
    a, b = x, y
    u0 = a - b * D
    lines8 = [[1 - a, 1], [1 + a, 1], [1 - b, 1], [1 + b, 1], [1 - (a - b), 1], [1 + (a - b), 1], [1 - (a + b), 1], [1 + (a + b), 1]]
    if which == 4:
        F = u0**4 - a**2 - b**2 * D**4 - 3 * (a**2 + b**2) * D**2 + 4 * a * b * D * (D**2 + 1) + 3 * D**2
        m = 4
        lines = lines8
    else:
        F = (u0**3 - a + b * D**3)**2
        m = 6
        # times (1-a^2)(1-b^2) / D^2: exponent 1 on the four lines 1 +- a, 1 +- b, 2 on the others
        lines = [[l, 1 if i < 4 else 2] for i, (l, e) in enumerate(lines8)]
    # orig: the chart (a, b) -> our (x, y) = ((1-a)/b, (1+a)/b): X = 1 - a, Y = 1 + a, W = b
    return Tensor(m, [pari.polcoef(F, k, D) for k in range(m + 1)], lines, [1 - a, 1 + a, b])


def to_chart0(t_ab):
    """from the chart (a, b) to the chart (x, y) = ((E - alpha)/beta, (E + alpha)/beta): a = (y-x)/(x+y), b = 2/(x+y)."""
    t = chg(t_ab, y - x, pari(2) + 0 * x, x + y)
    # orig should now be proportional to (x, y, 1)
    c = sub2(t.orig[2], 0, 0)
    assert all((O / c) - e == 0 for O, e in zip(t.orig, [x, y, pari(1)])), t.orig
    t.orig = [x, y, pari(1)]
    return t


SPECIAL = {
    'P1chart (x=v/u, y=1/u)': (y, pari(1) + 0 * x, x),
    'P2chart (x=1/u, y=v/u)': (pari(1) + 0 * x, y, x),
    'P3chart (x=1/u, y=(v-1)/u)': (pari(1) + 0 * x, y - 1, x),
    'generic chart (x=u/(1+2u+5v), y=v/(1+2u+5v))': (x, y, 1 + 2 * x + 5 * y),
}
