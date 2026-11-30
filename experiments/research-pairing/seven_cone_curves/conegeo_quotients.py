"""Written by an AI model, not read by a person.

Automorphisms visible from the equation, quotient genera, toric covers and point counts for the 12 classes of
non-separable cone curves C_Lambda (statements 7H-G-4, 7H-G-7, 7H-G-8 of CONE_CURVES.md).

For each class (m; eta), in the reduced coordinates (X, Y) of the lattice torus, F = sum eta_j (x_j - 1/x_j),
x_j = X^{a_j} Y^{b_j}:
 (1) the four points X, Y in {1, -1} lie on the curve and are smooth points (exact);
 (2) iota: (X, Y) -> (1/X, 1/Y) has exactly these four fixed points (it exchanges opposite edges of the polygon, so no
     fixed point on the boundary); Riemann-Hurwitz gives g(C/iota) = (g - 1)/2; cross-check: the number of pairs
     {w, -w} of non-zero interior lattice points;
 (3) sigma0 = the 2-torsion point with x_j(sigma0) = -1 for all j exists iff m_1 + m_2 + m_3 is even; translation by
     it preserves the curve; it has no fixed point in the torus and fixes the l_E boundary points of an edge E iff
     the primitive direction d_E of E has chi_{d_E}(sigma0) = +1; Riemann-Hurwitz; cross-check: g(C/sigma0) = number
     of interior lattice points w with chi_w(sigma0) = -1 (they are the monomials of the quotient curve's adjoints);
 (4) iota*sigma0 has no fixed point; g = (g + 1)/2;  g(C/<iota, sigma0>) from g + 2 g_G = g_iota + g_sigma + g_iota.sigma;
 (5) toric isogenies that stay unramified at the boundary: the index in Z^2 of the lattice spanned by the primitive
     edge directions (1 = none);
 (6) for each support: degree of the block-level curve over C_Lambda (4 g_index) and its ramification
     2 g~ - 2 - 4 g_index (2 g - 2), all of it at the boundary;
 (7) #C(F_p) of the smooth complete model for the primes 5 <= p < 100 and the Weil bound |p + 1 - N| <= 2 g sqrt(p)
     (a consistency check of the genus, not a proof of it).

Pure Python and numpy.  Run from the repository root:
    python3 -I experiments/research-pairing/seven_cone_curves/conegeo_quotients.py
Last line '# matches' if all cross-checks agree.
"""
import sys
from math import gcd, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import conegeo_lib as L   # noqa: E402
import numpy as np        # noqa: E402

print("Written by an AI model, not read by a person.")
ok = True


def check(cond, msg):
    global ok
    if not cond:
        ok = False
        print("CHECK FAILED:", msg)


def interior_points(hull):
    """Lattice points strictly inside the convex polygon (vertices in counter-clockwise order)."""
    xs = [p[0] for p in hull]
    ys = [p[1] for p in hull]
    n = len(hull)
    out = []
    for x in range(min(xs), max(xs) + 1):
        for y in range(min(ys), max(ys) + 1):
            if all(L.det((hull[(i + 1) % n][0] - hull[i][0], hull[(i + 1) % n][1] - hull[i][1]), (x - hull[i][0], y - hull[i][1])) > 0 for i in range(n)):
                out.append((x, y))
    return out


cases = L.cone_cases()
classes = {}
supports_of = {}
for k, l, vs, sh, op in cases:
    if L.family(vs) != "other":
        continue
    for eps in op:
        g, m, eta, perm, flips, glob = L.invariant(vs, eps)
        ws = L.canonical_triple(m)
        orbit = set()
        for st in (1, -1):
            for sr in (1, -1):
                e2 = tuple(e * (st if a % 2 else 1) * (sr if b % 2 else 1) for (a, b), e in zip(ws, eta))
                if e2[2] < 0:
                    e2 = tuple(-e for e in e2)
                orbit.add(e2)
        classes.setdefault((m, min(orbit)), set()).add(eta)
        supports_of.setdefault((m, min(orbit)), set()).add((k, l, tuple(vs), g))

print("class | genus g | polygon, edge lengths | g(C/iota) | sigma0 (s_X, s_Y), fixed boundary points, g(C/sigma0) | g(C/iota.sigma0) | g(C/<iota,sigma0>) | index of edge-direction lattice | smallest quotient genus")
smallest_all = []
for (m, rep), etas in sorted(classes.items()):
    eta = sorted(etas)[0]
    ws = L.canonical_triple(m)
    hull, area2, Bd, I, edges = L.polygon_data(ws)
    inter = interior_points(hull)
    check(len(inter) == I, "interior count %s" % (m,))
    # (1) the four 2-torsion points
    for sx in (1, -1):
        for sy in (1, -1):
            xs = [sx**(a % 2) * sy**(b % 2) for a, b in ws]      # x_j = +-1, so x_j - 1/x_j = 0
            gradX = sum(e * a * 2 * x for e, (a, b), x in zip(eta, ws, xs))
            gradY = sum(e * b * 2 * x for e, (a, b), x in zip(eta, ws, xs))
            check((gradX, gradY) != (0, 0), "2-torsion point singular %s" % (m,))
    # (2) iota
    g_iota = (I - 1) // 2
    check(2 * g_iota + 1 == I, "genus odd")
    pairs = {tuple(sorted([w, (-w[0], -w[1])])) for w in inter if w != (0, 0)}
    check(len(pairs) == g_iota, "pairs of interior points")
    # (3) sigma0
    sig = None
    for sx in (1, -1):
        for sy in (1, -1):
            if all(sx**(a % 2) * sy**(b % 2) == -1 for a, b in ws):
                sig = (sx, sy)
    check((sig is not None) == (sum(m) % 2 == 0), "sigma0 exists iff sum even")
    if sig is not None:
        fixed = 0
        for p, q, ell, _ in edges:
            d = ((q[0] - p[0]) // ell, (q[1] - p[1]) // ell)
            if sig[0]**(d[0] % 2) * sig[1]**(d[1] % 2) == 1:
                fixed += ell
        num = 2 * I - 2 - fixed
        check(num % 4 == 0, "Riemann-Hurwitz integrality")
        g_sigma = num // 4 + 1
        odd = [w for w in inter if sig[0]**(w[0] % 2) * sig[1]**(w[1] % 2) == -1]
        check(len(odd) == g_sigma, "odd-coset interior points %d vs %d" % (len(odd), g_sigma))
        g_is = (I + 1) // 2
        gG2 = g_iota + g_sigma + g_is - I
        check(gG2 % 2 == 0, "parity")
        g_G = gG2 // 2
        sig_txt = "%s, %d, %d" % (sig, fixed, g_sigma)
        is_txt, G_txt = str(g_is), str(g_G)
        smallest = g_G
    else:
        sig_txt, is_txt, G_txt = "none (sum of m odd)", "-", "-"
        smallest = g_iota
    smallest_all.append(smallest)
    # (5) edge directions
    dirs = []
    for p, q, ell, _ in edges:
        dirs.append(((q[0] - p[0]) // ell, (q[1] - p[1]) // ell))
    idx = 0
    for i in range(len(dirs)):
        for j in range(i + 1, len(dirs)):
            idx = gcd(idx, abs(L.det(dirs[i], dirs[j])))
    print("m=%s eta=%s | %d | %s %s | %d | %s | %s | %s | %d | %d" % (
        m, eta, I, "hexagon" if len(hull) == 6 else "parallelogram", sorted(e[2] for e in edges[: len(edges) // 2]), g_iota, sig_txt, is_txt, G_txt, idx, smallest))
print("smallest quotient genus by the visible group over the 12 classes: min %d, max %d" % (min(smallest_all), max(smallest_all)))
check(min(smallest_all) == 10, "minimum 10")

# (6) the block-level curve over C_Lambda
print("support | index g | degree 4g of the block-level curve over C_Lambda | genus of C_Lambda | genus of the block-level curve | ramification 2g~ - 2 - 4g(2g - 2) (all at the boundary)")
seen = set()
for (m, rep), sups in sorted(classes.items()):
    pass
for k, l, vs, sh, op in cases:
    if L.family(vs) != "other":
        continue
    gi, m = L.invariant(vs, op[0])[:2]
    I = L.polygon_data(L.canonical_triple(m))[3]
    I2 = L.polygon_data([(2 * v[0], 2 * v[1]) for v in vs])[3]
    ram = 2 * I2 - 2 - 4 * gi * (2 * I - 2)
    check(ram > 0, "ramification positive")
    print("  %d %d %s | %d | %d | %d | %d | %d" % (k, l, " ".join(str(v) for v in vs), gi, 4 * gi, I, I2, ram))

# (7) point counts
def primes(lo, hi):
    return [p for p in range(lo, hi) if all(p % d for d in range(2, isqrt(p) + 1))]


def count_points(ws, eta, p):
    """#C(F_p) of the smooth complete model (assuming good reduction).  p = 1 mod 4: points (X, Y) in (F_p^*)^2
    plus the F_p-rational boundary points; p = 3 mod 4: points (t, r) in P^1(F_p)^2 of the circle model (the
    boundary has no rational point)."""
    if p % 4 == 1:
        A = max(abs(w[0]) for w in ws)
        B = max(abs(w[1]) for w in ws)
        X = np.arange(1, p, dtype=np.int64)
        powX = {e: np.array([pow(int(x), e % (p - 1), p) for x in X], dtype=np.int64) for e in range(-A, A + 1)}
        powY = powX if A == B else {e: np.array([pow(int(x), e % (p - 1), p) for x in X], dtype=np.int64) for e in range(-B, B + 1)}
        tot = np.zeros((p - 1, p - 1), dtype=np.int64)
        for (a, b), e in zip(ws, eta):
            tot += e * (np.outer(powX[a], powY[b]) - np.outer(powX[-a], powY[-b]))
        n = int(np.count_nonzero(tot % p == 0))
        hull, area2, Bd, I, edges = L.polygon_data(ws)
        coef = {}
        for (a, b), e in zip(ws, eta):
            coef[(a, b)] = e
            coef[(-a, -b)] = -e
        for pp, q, ell, _ in edges:
            c = (-coef[pp] * coef[q]) % p          # u^ell = -c_P / c_Q = -c_P c_Q  (coefficients +-1)
            n += sum(1 for u in range(1, p) if pow(u, ell, p) == c)
        return n
    R, cont, bideg = L.circle_model(ws, eta)
    dA, dB = bideg
    M = np.zeros((dA + 1, dB + 1), dtype=np.int64)
    for (i, j), c in R.items():
        M[i, j] = (c * cont) % p
    ts = [(t, 1) for t in range(p)] + [(1, 0)]
    Va = np.array([[pow(a, i, p) * pow(b, dA - i, p) % p for i in range(dA + 1)] for a, b in ts], dtype=np.int64)
    Vb = np.array([[pow(a, j, p) * pow(b, dB - j, p) % p for j in range(dB + 1)] for a, b in ts], dtype=np.int64)
    E = (Va @ M % p) @ Vb.T % p
    return int(np.count_nonzero(E == 0))


PR = primes(5, 100)
print("point counts: class | N_p for p = %s | Weil bound holds at all of them" % PR)
for (m, rep), etas in sorted(classes.items()):
    eta = sorted(etas)[0]
    ws = L.canonical_triple(m)
    I = L.polygon_data(ws)[3]
    Ns = [count_points(ws, eta, p) for p in PR]
    weil = all((p + 1 - N)**2 <= 4 * I * I * p for p, N in zip(PR, Ns))
    check(weil, "Weil bound %s" % (m,))
    print("  m=%s eta=%s g=%d | %s | %s" % (m, eta, I, Ns, weil))
print("# matches" if ok else "# DIFFERS")
