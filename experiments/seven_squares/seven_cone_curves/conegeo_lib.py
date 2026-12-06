"""Written by an AI model, not read by a person.

Helpers for the scripts of this folder (prefix conegeo_): the residual cone supports of
../seven_goal_eliminations/residual_k6_l6_round13b.txt, their lattices, the invariant (m; eta) of statement 7H-G-2,
a reduced model over Q in two circle parameters, and exact polynomial arithmetic with Gaussian-integer
coefficients (dictionaries).  Pure Python; no PARI, no Sage.  Paths are taken relative to this file.
"""
import math
import re
from fractions import Fraction
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIST = HERE.parent / "seven_goal_eliminations" / "residual_k6_l6_round13b.txt"


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def read_list():
    """All lines of the list file: (k, l, [v1, v2, v3], shape, {signs: status})."""
    rows = []
    for line in LIST.read_text().splitlines():
        parts = [s.strip() for s in line.split("|")]
        if len(parts) != 4:
            continue
        k, l = map(int, parts[0].split())
        vs = [tuple(map(int, m)) for m in re.findall(r"\((-?\d+), (-?\d+)\)", parts[1])]
        sg = {}
        for item in parts[3].split(";"):
            m = re.match(r"\s*\((-?\d+), (-?\d+), (-?\d+)\):(.*)", item)
            sg[tuple(map(int, m.group(1, 2, 3)))] = m.group(4).strip()
        rows.append((k, l, vs, parts[2], sg))
    return rows


def cone_cases():
    """The supports with at least one OPEN[cone] sign pattern: (k, l, vs, shape, [open sign patterns])."""
    out = []
    for k, l, vs, sh, sg in read_list():
        op = [s for s in sorted(sg, reverse=True) if sg[s] == "OPEN[cone]"]
        if op:
            out.append((k, l, vs, sh, op))
    return out


def family(vs):
    """'diagonal', 'symmetric' (the six separable supports of (R2), done by the sibling agents) or 'other'."""
    c = [abs(det(vs[1], vs[2])), abs(det(vs[2], vs[0])), abs(det(vs[0], vs[1]))]
    if 0 in c:
        return "diagonal"
    if len(set(c)) < 3:
        return "symmetric"
    return "other"


def minors(vs):
    return (det(vs[1], vs[2]), det(vs[2], vs[0]), det(vs[0], vs[1]))


def lattice_basis(vs):
    """A basis (two vectors of Z^2) of the lattice spanned by the three vectors (column-style Hermite reduction)."""
    rows = [list(v) for v in vs]
    # integer row reduction of the 3 x 2 matrix
    basis = []
    col = 0
    rows = [r for r in rows]
    for col in range(2):
        rows = [r for r in rows if any(r)]
        piv = [r for r in rows if r[col] != 0]
        rest = [r for r in rows if r[col] == 0]
        while len(piv) > 1:
            piv.sort(key=lambda r: abs(r[col]))
            a = piv[0]
            new = [a]
            for r in piv[1:]:
                q = r[col] // a[col]
                r2 = [r[0] - q * a[0], r[1] - q * a[1]]
                if r2[col] != 0:
                    new.append(r2)
                elif any(r2):
                    rest.append(r2)
            piv = new
        if piv:
            basis.append(tuple(piv[0]))
        rows = rest
    assert len(basis) == 2
    return basis


def coords(v, basis):
    """Coordinates of v in the basis (exact; v must lie in the lattice)."""
    d = det(basis[0], basis[1])
    a = Fraction(det(v, basis[1]), d)
    b = Fraction(det(basis[0], v), d)
    assert a.denominator == 1 and b.denominator == 1
    return (int(a), int(b))


def invariant(vs, eps):
    """(g, m, eta, perm, flips, glob): g = index of the lattice, m = sorted primitive triple of |minors|/g, eta
    the signs after replacing v_j by -v_j where the minor is negative, normalised by the global sign glob so
    that the eta of the largest m is +1; perm = the permutation used (index into vs for each sorted position);
    flips = the sign of each minor in sorted order (the sorted vectors are flips_j * v_perm_j)."""
    c = minors(vs)
    g = math.gcd(*c)
    cp = [x // g for x in c]
    items = []
    for j in range(3):
        s = 1 if cp[j] >= 0 else -1
        items.append((abs(cp[j]), eps[j] * s, j, s))
    items.sort(key=lambda it: (it[0], it[2]))
    glob = 1 if items[2][1] > 0 else -1
    m = tuple(it[0] for it in items)
    eta = tuple(it[1] * glob for it in items)
    perm = tuple(it[2] for it in items)
    flips = tuple(it[3] for it in items)      # w_j = flips_j * v_perm_j
    return g, m, eta, perm, flips, glob


def reduce_triple(ws):
    """Apply an element of GL_2(Z) to three vectors of Z^2 to make the bounding box small: minimise
    (max|a| * max|b|, max|a|, max|b|, the vectors themselves).  Search over matrices with entries in -6..6."""
    best = None
    rng = range(-6, 7)
    for a, b, c, d in product(rng, repeat=4):
        if a * d - b * c not in (1, -1):
            continue
        new = tuple((a * w[0] + b * w[1], c * w[0] + d * w[1]) for w in ws)
        A = max(abs(w[0]) for w in new)
        B = max(abs(w[1]) for w in new)
        key = (A * B, A, B, tuple(-x for w in new for x in w))
        if best is None or key < best[0]:
            best = (key, new, (a, b, c, d))
    return best[1], best[2]


def canonical_triple(m):
    """Three vectors w_1, w_2, w_3 of Z^2 spanning Z^2 with m_1 w_1 + m_2 w_2 + m_3 w_3 = 0 (m a primitive triple
    of positive integers), in the reduced form of reduce_triple; depends only on m."""
    m1, m2, m3 = m
    g12 = math.gcd(m1, m2)
    # relation lattice: find basis of {x in Z^3 : m.x = 0}^perp ... simpler: w_j = columns of a 2 x 3 integer matrix
    # whose kernel is Z m.  Rows: r1 = (m2, -m1, 0)/g12, r2 = (u m3 ..) with r2.m = 0 completing to a saturated lattice.
    # r2 = (a, b, -g12) with a m1 + b m2 = g12 m3 ... take (x, y) with x m1 + y m2 = g12, then a = x m3, b = y m3.
    x, y = ext_gcd(m1, m2)
    r1 = (m2 // g12, -m1 // g12, 0)
    r2 = (x * m3, y * m3, -g12)
    # Lagrange reduction of the rank-2 lattice Z r1 + Z r2 in Z^3 (shortest basis), then the bounded search
    dot = lambda a, b: sum(p * q for p, q in zip(a, b))
    while True:
        if dot(r1, r1) > dot(r2, r2):
            r1, r2 = r2, r1
        q = round(Fraction(dot(r1, r2), dot(r1, r1)))
        if q == 0:
            break
        r2 = tuple(b - q * a for a, b in zip(r1, r2))
    ws = [(r1[j], r2[j]) for j in range(3)]
    d = (det(ws[1], ws[2]), det(ws[2], ws[0]), det(ws[0], ws[1]))
    assert tuple(abs(t) for t in d) == tuple(m) and (d[0] > 0) == (d[1] > 0) == (d[2] > 0), (d, m)
    return reduce_triple(ws)[0]


def ext_gcd(a, b):
    """(x, y) with x a + y b = gcd(a, b)."""
    x0, y0, x1, y1 = 1, 0, 0, 1
    while b:
        q = a // b
        a, b = b, a - q * b
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    return x0, y0


# ---------------------------------------------------------------- polygon ----------------------------------------

def convex_hull(points):
    pts = sorted(set(points))
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lower = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def polygon_data(ws):
    """Newton polygon of sum eta_j (chi_{w_j} - chi_{-w_j}) in Z^2: vertices, twice the area, number of boundary
    lattice points, number of interior lattice points (Pick), and the edges as (vertex, vertex, lattice length)."""
    pts = [w for w in ws] + [(-w[0], -w[1]) for w in ws]
    hull = convex_hull(pts)
    n = len(hull)
    area2 = abs(sum(det(hull[i], hull[(i + 1) % n]) for i in range(n)))
    edges = []
    B = 0
    for i in range(n):
        p, q = hull[i], hull[(i + 1) % n]
        ell = math.gcd(q[0] - p[0], q[1] - p[1])
        support_on_edge = [w for w in set(pts) if det((q[0] - p[0], q[1] - p[1]), (w[0] - p[0], w[1] - p[1])) == 0]
        edges.append((p, q, ell, len(support_on_edge)))
        B += ell
    interior = (area2 - B + 2) // 2
    assert area2 - B + 2 == 2 * interior
    return hull, area2, B, interior, edges


# ------------------------------------------------- polynomials with Gaussian-integer coefficients ----------------

def gi_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def one_var_power(n, sign):
    """Coefficients of (1 + sign * i * t)^n as a list of Gaussian integers (index = degree)."""
    out = []
    for j in range(n + 1):
        c = math.comb(n, j)
        u = [(1, 0), (0, 1), (-1, 0), (0, -1)][j % 4]
        if sign < 0 and j % 2 == 1:
            u = (-u[0], -u[1])
        out.append((c * u[0], c * u[1]))
    return out


def norm_power(n):
    """Coefficients of (1 + t^2)^n."""
    out = [0] * (2 * n + 1)
    for j in range(n + 1):
        out[2 * j] = math.comb(n, j)
    return out


def circle_model(ws, eta):
    """R(t, r) in Z[t, r] (dictionary (i, j) -> coefficient of t^i r^j) with
        R = (1 + t^2)^A (1 + r^2)^B * sum_j eta_j Im(X^{a_j} Y^{b_j}),   X = (1 + i t)/(1 - i t), Y = (1 + i r)/(1 - i r),
    A = max |a_j|, B = max |b_j|.  X^a = (1 + i t)^(2a) / (1 + t^2)^a."""
    A = max(abs(w[0]) for w in ws)
    B = max(abs(w[1]) for w in ws)
    R = {}
    for (a, b), e in zip(ws, eta):
        pa = one_var_power(2 * abs(a), 1 if a >= 0 else -1)
        na = norm_power(A - abs(a))
        pb = one_var_power(2 * abs(b), 1 if b >= 0 else -1)
        nb = norm_power(B - abs(b))
        ta = {}
        for i, c in enumerate(pa):
            for i2, d in enumerate(na):
                if d:
                    z = ta.get(i + i2, (0, 0))
                    ta[i + i2] = (z[0] + c[0] * d, z[1] + c[1] * d)
        tb = {}
        for i, c in enumerate(pb):
            for i2, d in enumerate(nb):
                if d:
                    z = tb.get(i + i2, (0, 0))
                    tb[i + i2] = (z[0] + c[0] * d, z[1] + c[1] * d)
        for i, c in ta.items():
            for j, d in tb.items():
                im = gi_mul(c, d)[1]
                if im:
                    R[(i, j)] = R.get((i, j), 0) + e * im
    R = {k: v for k, v in R.items() if v}
    cont = 0
    for v in R.values():
        cont = math.gcd(cont, v)
    R = {k: v // cont for k, v in R.items()}
    return R, cont, (2 * A, 2 * B)


def poly_str(R, x="t", y="r"):
    """PARI/Sage-readable string of the dictionary polynomial."""
    terms = []
    for (i, j) in sorted(R):
        terms.append("(%d)*%s^%d*%s^%d" % (R[(i, j)], x, i, y, j))
    return "+".join(terms) if terms else "0"


def laurent_model(ws, eta):
    """The Laurent polynomial sum_j eta_j (X^{a_j} Y^{b_j} - X^{-a_j} Y^{-b_j}) times X^A Y^B, as a dictionary."""
    A = max(abs(w[0]) for w in ws)
    B = max(abs(w[1]) for w in ws)
    F = {}
    for (a, b), e in zip(ws, eta):
        F[(A + a, B + b)] = F.get((A + a, B + b), 0) + e
        F[(A - a, B - b)] = F.get((A - a, B - b), 0) - e
    return {k: v for k, v in F.items() if v}, (A, B)


def eval_circle(t):
    """The norm-one element (1 + i t)/(1 - i t) for a Fraction t, as a pair of Fractions (re, im)."""
    d = 1 + t * t
    return ((1 - t * t) / d, 2 * t / d)


def cpow(z, n):
    """z^n for a pair of Fractions with z of norm one (negative n = conjugate)."""
    if n < 0:
        z = (z[0], -z[1])
        n = -n
    r = (Fraction(1), Fraction(0))
    for _ in range(n):
        r = (r[0] * z[0] - r[1] * z[1], r[0] * z[1] + r[1] * z[0])
    return r


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
