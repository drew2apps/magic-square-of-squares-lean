"""Written by an AI model, not read by a person.

Rational points of the cone curves: the trivial (torsion) points and a bounded exact search (statements 7H-G-6,
7H-G-9 of CONE_CURVES.md).

Part 0  Control of the search routine on 20 planted points (weighted curves with the same monomials).
Part 1  For the 36 non-separable invariants (m; eta): which of the 16 rational torsion points (X, Y in {1, -1, i, -i})
        of the lattice torus lie on the curve C_Lambda, and which coordinate x_j = X^{a_j} Y^{b_j} is +-1 there.
Part 2  For one representative of each of the 12 classes of C_Lambda: ALL rational points (t, r) for which one of the
        two circle parameters has height <= H1 (the other one is found as an exact rational root, of any height).
Part 3  For each of the 88 open sign patterns of the 28 non-separable supports: ALL rational points (tau, rho) of the
        curve in the parameters tau = Im(a)/Re(a), rho = Im(b)/Re(b) of the two Gaussian blocks (Z = ((1+i tau)/(1-i tau))^2,
        W likewise) for which one of tau, rho has height <= H2.  A point with tau, rho not in {0, 1, -1, infinity}
        would be a seven-square configuration with centre N(a)^k N(b)^l; it would be printed with 'NON-TRIVIAL'
        and checked against relation (E).

Method (exact): a rational point reduces modulo every prime to a point of the reduced bihomogeneous equation, so a
value t = a/b for which the equation has no solution r in P^1(F_p) for some prime p of the list is discarded; for
the survivors the polynomial in r is built with integer arithmetic and its rational roots are found with PARI
(nfroots), and r = infinity is tested through the leading coefficient.  Negative t are covered by the symmetry
(t, r) -> (-t, -r).

Uses numpy and PARI (cypari2); no Sage.  Run from the repository root:
    python3 -I experiments/research-pairing/seven_cone_curves/conegeo_points.py [H1 H2]
Defaults H1 = 3000, H2 = 1000.  Last line: '# matches' if every curve has exactly the expected trivial points
and no other point; '# DIFFERS' otherwise.
"""
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import conegeo_lib as L   # noqa: E402
import numpy as np        # noqa: E402
import cypari2            # noqa: E402

print("Written by an AI model, not read by a person.")
pari = cypari2.Pari()
H1 = int(sys.argv[1]) if len(sys.argv) > 2 else 3000
H2 = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
PRIMES = [29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131]
ok = True
INF = "inf"


def sieve_tables(M):
    """For each prime p of the list: boolean table tab[a, b] = (the form sum M[i, j] a^i b^(dA-i) c^j d^(dB-j) has a
    zero (c : d) in P^1(F_p))."""
    dA, dB = M.shape[0] - 1, M.shape[1] - 1
    tabs = []
    for p in PRIMES:
        Mp = np.array([[int(x) % p for x in row] for row in M.tolist()], dtype=np.int64)
        a = np.repeat(np.arange(p), p)
        b = np.tile(np.arange(p), p)
        Va = np.empty((p * p, dA + 1), dtype=np.int64)
        pa = np.ones(p * p, dtype=np.int64)
        powa = [pa.copy()]
        for _ in range(dA):
            pa = pa * a % p
            powa.append(pa.copy())
        pb = np.ones(p * p, dtype=np.int64)
        powb = [pb.copy()]
        for _ in range(dA):
            pb = pb * b % p
            powb.append(pb.copy())
        for i in range(dA + 1):
            Va[:, i] = powa[i] * powb[dA - i] % p
        c = np.concatenate([np.arange(p), [1]])
        d = np.concatenate([np.ones(p, dtype=np.int64), [0]])
        Vc = np.empty((p + 1, dB + 1), dtype=np.int64)
        for j in range(dB + 1):
            Vc[:, j] = np.array([pow(int(cc), j, p) * pow(int(dd), dB - j, p) % p for cc, dd in zip(c, d)])
        E = (Va @ Mp % p) @ Vc.T % p
        tabs.append((E == 0).any(axis=1).reshape(p, p))
    return tabs


def rational_roots(coeffs):
    """Rational roots (Fractions) of sum coeffs[j] r^j, plus INF when the top coefficient vanishes."""
    out = []
    top = len(coeffs) - 1
    if coeffs[top] == 0:
        out.append(INF)
    if all(c == 0 for c in coeffs):
        return ["ALL"]
    P = pari("Pol(%s)" % str(list(reversed(coeffs))))
    for root in pari.nfroots(None, P):
        out.append(Fraction(int(pari.numerator(root)), int(pari.denominator(root))))
    return out


def points_first_bounded(M, H):
    """All (t, r) with M(t, r) = 0, t = a/b >= 0 of height <= H or t = infinity; r any rational or infinity."""
    dA, dB = M.shape[0] - 1, M.shape[1] - 1
    tabs = sieve_tables(M)
    Mi = M.tolist()
    found = []
    survivors = [(1, 0)]
    bs = np.arange(1, H + 1, dtype=np.int64)
    nsurv = 0
    for a in range(0, H + 1):
        b = bs[np.gcd(a, bs) == 1] if a > 0 else np.array([1], dtype=np.int64)
        for p, tab in zip(PRIMES, tabs):
            if len(b) == 0:
                break
            b = b[tab[a % p, b % p]]
        for bb in b.tolist():
            survivors.append((a, bb))
    for a, b in survivors:
        nsurv += 1
        coeffs = [sum(Mi[i][j] * a**i * b**(dA - i) for i in range(dA + 1)) for j in range(dB + 1)]
        for r in rational_roots(coeffs):
            found.append((INF if b == 0 else Fraction(a, b), r))
    return found, nsurv


def all_points(R, bideg, H):
    """Union of the two one-sided searches, closed under (t, r) -> (-t, -r)."""
    M = np.zeros((bideg[0] + 1, bideg[1] + 1), dtype=object)
    for (i, j), c in R.items():
        M[i, j] = c
    pts = set()
    f1, n1 = points_first_bounded(M, H)
    f2, n2 = points_first_bounded(M.T.copy(), H)
    for t, r in f1:
        pts.add((t, r))
    for r, t in f2:
        pts.add((t, r))
    neg = lambda x: x if x == INF else -x
    pts |= {(neg(t), neg(r)) for t, r in pts}
    return pts, n1 + n2


def circle_value(t):
    """(1 + i t)/(1 - i t) as exact pair, t Fraction or INF."""
    if t == INF:
        return (Fraction(-1), Fraction(0))
    return L.eval_circle(t)


UNITS = {(1, 0): "1", (-1, 0): "-1", (0, 1): "i", (0, -1): "-i"}
TORS_T = [Fraction(0), INF, Fraction(1), Fraction(-1)]     # X = 1, -1, i, -i

# ----------------------------------------------------------------------------------------------------- Part 0
# Control of the search routine: a rational point (t0, r0) is planted on a weighted curve
#     lam_1 Im x_1 + lam_2 Im x_2 + lam_3 Im x_3 = 0,   lam = (s_2 s_3, s_1 s_3, -2 s_1 s_2) cleared of denominators, s_j = Im x_j(t0, r0),
# (same monomials, other integer coefficients) and the same routine must return it.
import random   # noqa: E402
rng = random.Random(1129)
CTRL_H = 400
nctrl = nfound = 0
for m_c in [(6, 20, 21), (1, 19, 24), (7, 25, 27), (11, 32, 35), (8, 35, 36)]:
    ws_c = L.canonical_triple(m_c)
    for _ in range(4):
        while True:
            t0 = Fraction(rng.randint(2, CTRL_H), rng.randint(2, CTRL_H))
            r0 = Fraction(rng.randint(-10**4, 10**4), rng.randint(2, 10**4))     # the second coordinate may be large
            if rng.random() < 0.5:
                t0, r0 = r0, t0
            X0, Y0 = L.eval_circle(t0), L.eval_circle(r0)
            ss = [L.cmul(L.cpow(X0, a), L.cpow(Y0, b))[1] for a, b in ws_c]
            if all(ss) and t0 not in (1, -1) and r0 not in (1, -1):
                break
        lam = [ss[1] * ss[2], ss[0] * ss[2], -2 * ss[0] * ss[1]]
        den = 1
        for x in lam:
            den = den * x.denominator // gcd(den, x.denominator)
        lam = [int(x * den) for x in lam]
        Rc, contc, bidegc = L.circle_model(ws_c, lam)
        ptsc, _ = all_points(Rc, bidegc, CTRL_H)
        nctrl += 1
        if (t0, r0) in ptsc and (-t0, -r0) in ptsc:
            nfound += 1
        else:
            ok = False
print("Part 0. control: %d planted points on weighted curves (one coordinate of height <= %d, the other up to 10^4), returned by the search: %d" % (nctrl, CTRL_H, nfound))

# ----------------------------------------------------------------------------------------------------- Part 1
cases = L.cone_cases()
inv = {}
for k, l, vs, sh, op in cases:
    if L.family(vs) != "other":
        continue
    for eps in op:
        g, m, eta, perm, flips, glob = L.invariant(vs, eps)
        inv.setdefault((m, eta), []).append((k, l, tuple(vs), eps))
keys = sorted(inv)
print("Part 1. torsion points on C_Lambda for the %d non-separable invariants (X, Y in {1, -1, i, -i}; listed: X, Y and the three x_j)" % len(keys))
tors = {}
for m, eta in keys:
    ws = L.canonical_triple(m)
    here = []
    for t in TORS_T:
        for r in TORS_T:
            X, Y = circle_value(t), circle_value(r)
            xs = [L.cmul(L.cpow(X, a), L.cpow(Y, b)) for a, b in ws]
            if sum(e * x[1] for e, x in zip(eta, xs)) == 0:
                here.append((t, r))
                nreal = sum(1 for x in xs if x[1] == 0)
                if nreal == 0:
                    ok = False
    tors[(m, eta)] = set(here)
    two = [(t, r) for t, r in here if t in (0, INF) and r in (0, INF)]
    four = [(t, r) for t, r in here if (t, r) not in two]
    desc = []
    for t, r in four:
        X, Y = circle_value(t), circle_value(r)
        xs = [L.cmul(L.cpow(X, a), L.cpow(Y, b)) for a, b in ws]
        desc.append("(X,Y)=(%s,%s): x=(%s)" % (UNITS[X], UNITS[Y], ",".join(UNITS[x] for x in xs)))
    print("  m=%s eta=%s: %d torsion points = %d of order <= 2 + %d of order 4%s" % (m, eta, len(here), len(two), len(four), (": " + "; ".join(desc)) if desc else ""))
    if len(two) != 4:
        ok = False
print("  (every torsion point on a curve has at least one x_j = +-1; the 4 points of order <= 2 are on every curve)")

# ----------------------------------------------------------------------------------------------------- Part 2
print("Part 2. all rational points of C_Lambda with one circle parameter of height <= %d (one representative (m; eta) per class)" % H1)
reps = {}
for m, eta in keys:
    ws = L.canonical_triple(m)
    orbit = set()
    for st in (1, -1):
        for sr in (1, -1):
            e2 = tuple(e * (st if a % 2 else 1) * (sr if b % 2 else 1) for (a, b), e in zip(ws, eta))
            if e2[2] < 0:
                e2 = tuple(-e for e in e2)
            orbit.add(e2)
    reps.setdefault((m, min(orbit)), []).append(eta)
nrep = 0
for (m, rep), etas in sorted(reps.items()):
    eta = sorted(etas)[0]
    ws = L.canonical_triple(m)
    R, cont, bideg = L.circle_model(ws, eta)
    pts, nsurv = all_points(R, bideg, H1)
    extra = pts - tors[(m, eta)]
    missing = tors[(m, eta)] - pts
    nrep += 1
    print("  m=%s eta=%s: values surviving the sieve %d; rational points found %d; torsion %d; non-torsion %d%s" % (
        m, eta, nsurv, len(pts), len(pts & tors[(m, eta)]), len(extra), "" if not extra else "  NON-TORSION: %s" % sorted(map(str, extra))))
    if extra or missing:
        ok = False
print("  classes searched: %d" % nrep)

# ----------------------------------------------------------------------------------------------------- Part 3
print("Part 3. all rational points (tau, rho) of the block-level curve with tau or rho of height <= %d, per support and open sign pattern" % H2)
TRIV = {(t, r) for t in TORS_T for r in TORS_T}


def check_E(k, l, vs, eps, tau, rho):
    """Relation (E) for the Gaussian integers a = den + i num of tau, b likewise; returns (a, b, T6/(2i), x-values)."""
    def gint(t):
        return (1, 0) if t == 0 else ((0, 1) if t == INF else (t.denominator, t.numerator))
    a, b = gint(tau), gint(rho)
    ab, bb = (a[0], -a[1]), (b[0], -b[1])

    def gpow(z, n):
        r = (1, 0)
        for _ in range(n):
            r = L.gi_mul(r, z)
        return r
    xs = []
    for (al, be) in vs:
        G = L.gi_mul(L.gi_mul(gpow(a, k + al), gpow(ab, k - al)), L.gi_mul(gpow(b, l + be), gpow(bb, l - be)))
        xs.append(L.gi_mul(G, G)[1])
    return a, b, sum(e * x for e, x in zip(eps, xs)), xs


npat = 0
nontriv = 0
for k, l, vs, sh, op in cases:
    if L.family(vs) != "other":
        continue
    line = []
    for eps in op:
        vs2 = [(2 * v[0], 2 * v[1]) for v in vs]
        R, cont, bideg = L.circle_model(vs2, eps)
        pts, nsurv = all_points(R, bideg, H2)
        npat += 1
        extra = pts - TRIV
        if pts & TRIV != TRIV:
            ok = False
        line.append("%s: %d points (%d trivial, %d other; sieve survivors %d)" % (eps, len(pts), len(pts & TRIV), len(extra), nsurv))
        for tau, rho in sorted(extra, key=str):
            nontriv += 1
            ok = False
            a, b, T6, xs = check_E(k, l, vs, eps, tau, rho)
            print("  NON-TRIVIAL POINT support %s signs %s: tau=%s rho=%s, a=%s, b=%s, sum eps Im(G^2) = %d, x-values %s" % (vs, eps, tau, rho, a, b, T6, xs))
    print("  %d %d %s | %s" % (k, l, " ".join(str(v) for v in vs), "; ".join(line)))
print("  sign patterns searched: %d; non-trivial points: %d" % (npat, nontriv))
print("# matches" if ok else "# DIFFERS")
