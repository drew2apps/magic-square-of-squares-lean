"""Written by an AI model, not read by a person.

Theorem C of LONG_SHOTS.md (side families with a cyclotomic factor, all exponents of the other prime at once).

Side family (K, AL, e1, e3), 0 < AL < K, g = K - AL:
    U(X) = e1 X^{4K} + Xbar^{4K} + e3 X^{2(K+AL)} Xbar^{2g} = mu * Y^{4L}        (X above p, Y above q, mu in Z)
P(z) = e1 z^{2K} + e3 z^{K+AL} + 1 = U / Xbar^{4K} with z = (X/Xbar)^2;  Pstar(z) = z^{2K} + e3 z^g + e1.
G = gcd(P, Pstar) (degree d), Q = P/G in Z[z], L1 = sum of |coefficients| of Q.
Theorem C:  q^{2L} <= L1 * p^{2K-d};  with Lemma A of round 10 (p^{8g} <= 4 q^{2L} if e1 = +1, p^{4g} <= 2 q^{2L}
if e1 = -1) this gives  p^E <= c * L1,  E = (8g or 4g) + d - 2K,  c = 4 or 2.  If E > 0 only finitely many p are
left, each tested here exactly (is the primitive part of U a unit times a 4L-th power of a Gaussian prime?).

The script
  1. reads the three round-10 residual lists, recomputes the normal form of every open side sign pattern and
     verifies the formal identity T6 = cs (Ybar^{4L} U - Y^{4L} conj U);
  2. for every family with K <= KMAX computes G, d, Q, L1, E (sympy: exact gcd and division in Z[z]) and, when
     d >= 1 and E > 0, runs the finite check over all primes p = 1 (mod 4) with p^E <= c L1;
  3. checks the ingredients of the proof exactly on Gaussian primes: N_c = Xbar^{2d} G(z) is a rational
     integer, U = N_c * U', |U'| <= L1 p^{2K-d}, Im U = e3 p^{2g} Im X^{4AL} (e1 = +1), Re U = e3 p^{2g} Re X^{4AL}
     (e1 = -1), and Lemma T (v_3(Re U) <= 1 for e1 = +1; 3 does not divide Re U for e1 = -1);
  4. counts the residual supports all of whose open sign patterns are closed.

Run from the repository root (about 1 s):
    python3 -I experiments/research-pairing/hourglass_long_shots/cyclo_sizes.py
"""
import sys
from math import gcd
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lslib as L  # noqa: E402

KMAX = 16
z = sp.symbols("z")
ok = True
print("Written by an AI model, not read by a person.  Output of cyclo_sizes.py")


def family(K, AL, e1, e3):
    P = sp.Poly(e1 * z ** (2 * K) + e3 * z ** (K + AL) + 1, z, domain="ZZ")
    Ps = sp.Poly(z ** (2 * K) + e3 * z ** (K - AL) + e1, z, domain="ZZ")
    G = sp.gcd(P, Ps)
    if G.LC() < 0:
        G = -G
    Q, R = sp.div(P, G)
    assert R.is_zero and all(c.is_integer for c in Q.all_coeffs())
    d = G.degree()
    L1 = sum(abs(int(c)) for c in Q.all_coeffs())
    g = K - AL
    E = (8 * g if e1 == 1 else 4 * g) + d - 2 * K
    c = 4 if e1 == 1 else 2
    return G, Q, d, L1, E, c


def poly_at(poly, X, deg):
    """Xbar^{2 deg} * poly((X/Xbar)^2) as a Gaussian integer."""
    Xb = L.gconj(X)
    tot = (0, 0)
    for (i,), cf in poly.terms():
        t = L.gmul(L.gpow(X, 2 * i), L.gpow(Xb, 2 * (deg - i)))
        tot = (tot[0] + int(cf) * t[0], tot[1] + int(cf) * t[1])
    return tot


_fam = {}


def fam(K, AL, e1, e3):
    key = (K, AL, e1, e3)
    if key not in _fam:
        _fam[key] = family(*key)
    return _fam[key]


_closed = {}


def closed_by_C(K, AL, e1, e3):
    """(True, number of primes tested, bound) if Theorem C plus the finite check closes the family for all L."""
    key = (K, AL, e1, e3)
    if key in _closed:
        return _closed[key]
    G, Q, d, L1, E, c = fam(*key)
    if d == 0 or E <= 0:
        _closed[key] = (False, 0, None)
        return _closed[key]
    bound = L.iroot(c * L1, E)
    hits = []
    primes = L.primes_1mod4(bound)
    for p in primes:
        X = L.gauss_prime(p)
        U = L.U_value(K, AL, e1, e3, X)
        cont, sol = L.solution_test(U)
        if sol is not None:
            hits.append((p, cont, sol))
    _closed[key] = (len(hits) == 0, len(primes), bound, hits)
    return _closed[key]


# ---- 1. residual lists, normal forms ----
print("1. open side sign patterns of the round-10 residual lists (formal identity verified for each)")
files = ["input_residual_k6_l6.txt", "input_residual_k16_l1.txt", "input_residual_k10_l2.txt"]
supports = {}
for f in files:
    for (k, l, vecs, famname, st) in L.read_residual(HERE / f):
        supports.setdefault(f, []).append((k, l, vecs, famname, st))
npat = 0
fam_needed = {}
for f in files:
    for (k, l, vecs, famname, st) in supports[f]:
        for eps, s in st.items():
            if s.startswith("OPEN-side"):
                nf = L.side_normal_form(k, l, vecs, eps)
                assert nf is not None
                npat += 1
                fam_needed.setdefault(nf[1:5], set()).add((f, k, l, tuple(vecs), eps))
                cyc = "cyclotomic" in s
                if cyc != (fam(*nf[1:5])[2] > 0):
                    ok = False
                    print("   DISAGREEMENT with the round-10 label:", k, l, vecs, eps, s)
print("   open side sign patterns read: %d; distinct families (K, AL, e1, e3): %d; labels agree: %s"
      % (npat, len(fam_needed), ok))

# ---- 2. all families K <= KMAX ----
print("2. families with a cyclotomic factor, K <= %d: K AL e1 e3 | d | L1 | E | status" % KMAX)
ncyc = nclosed = 0
closed_list = []
for K in range(2, KMAX + 1):
    for AL in range(1, K):
        for e1 in (1, -1):
            for e3 in (1, -1):
                G, Q, d, L1, E, c = fam(K, AL, e1, e3)
                if d == 0:
                    continue
                ncyc += 1
                if E <= 0:
                    status = "not covered (E <= 0)"
                else:
                    res = closed_by_C(K, AL, e1, e3)
                    if res[0]:
                        nclosed += 1
                        closed_list.append((K, AL, e1, e3))
                        status = "CLOSED for all exponents of the other prime: p^%d <= %d, %d primes p <= %d tested, 0 hits" \
                            % (E, c * L1, res[1], res[2])
                    else:
                        status = "HITS %s" % (res[3],)
                        ok = False
                print("   %2d %2d %+d %+d | %2d | %4d | %3d | %s" % (K, AL, e1, e3, d, L1, E, status))
print("   families with d >= 1: %d; closed by Theorem C and the finite check: %d" % (ncyc, nclosed))
fam43 = all((4 * g, 3 * g, 1, e3) in closed_list for g in (1, 2, 3, 4) for e3 in (1, -1))
print("   the families (4g, 3g, +1, +-1), g = 1..4, are all closed: %s" % fam43)
fam53 = all((5 * g, 3 * g, -1, 1) in closed_list for g in (1, 2, 3))
print("   the families (5g, 3g, -1, +1), g = 1..3, are all closed: %s" % fam53)
for e3 in (1, -1):
    assert sp.expand((z ** 2 + e3 * z + 1) * (z ** 6 - z ** 4 + e3 * z ** 3 - e3 * z + 1) - (z ** 8 + e3 * z ** 7 + 1)) == 0
assert sp.expand(-(z ** 4 - z ** 2 + 1) * (z ** 6 - z ** 2 - 1) - (-z ** 10 + z ** 8 + 1)) == 0
print("   the two factorisations of Corollary C1 hold (sympy)")
ok = ok and fam43 and fam53

# ---- 3. ingredients of the proof, exact tests ----
print("3. exact tests of the ingredients on Gaussian primes above p <= 400 (and conjugates)")
tested = 0
bad = 0
prs = L.primes_1mod4(400)
for K in range(2, 13):
    for AL in range(1, K):
        for e1 in (1, -1):
            for e3 in (1, -1):
                G, Q, d, L1, E, c = fam(K, AL, e1, e3)
                g = K - AL
                for p in prs[:: max(1, K // 3)]:
                    for X in (L.gauss_prime(p), L.gconj(L.gauss_prime(p))):
                        tested += 1
                        U = L.U_value(K, AL, e1, e3, X)
                        X4 = L.gpow(X, 4 * AL)
                        if e1 == 1:
                            if U[1] != e3 * p ** (2 * g) * X4[1]:
                                bad += 1
                            v3 = 0
                            t = U[0]
                            while t % 3 == 0:
                                t //= 3
                                v3 += 1
                            if v3 > 1:
                                bad += 1
                            x1 = L.gpow(X, 4)[0]
                            eps3 = 1 if x1 % 3 == 1 else -1
                            if (v3 == 1) != (e3 == eps3 ** g):
                                bad += 1
                        else:
                            if U[0] != e3 * p ** (2 * g) * X4[0] or U[0] % 3 == 0:
                                bad += 1
                        if d > 0:
                            Nc = poly_at(G, X, d)
                            Up = poly_at(Q, X, 2 * K - d)
                            if Nc[1] != 0 or Nc[0] == 0 or L.gmul(Nc, Up) != U:
                                bad += 1
                            if Up[0] ** 2 + Up[1] ** 2 > L1 ** 2 * p ** (2 * (2 * K - d)):
                                bad += 1
                            cont = gcd(abs(U[0]), abs(U[1]))
                            if cont % abs(Nc[0]) != 0:
                                bad += 1
print("   cases (family, prime, orientation): %d; failures: %d" % (tested, bad))
ok = ok and bad == 0

# ---- 4. counts ----
print("4. residual supports all of whose open sign patterns are closed by Theorem C")
for f in files:
    tot = clo = 0
    side_tot = 0
    which_closed = []
    for (k, l, vecs, famname, st) in supports[f]:
        if f == "input_residual_k6_l6.txt" and (k, l) in ((4, 1), (1, 4)):
            continue          # closed by Theorem P4 of round 10; not among the 153
        tot += 1
        if "side" not in famname:
            continue
        side_tot += 1
        allc = True
        for eps, s in st.items():
            if s.startswith("OPEN"):
                nf = L.side_normal_form(k, l, vecs, eps)
                if nf is None or not closed_by_C(*nf[1:5])[0]:
                    allc = False
        if allc:
            clo += 1
            which_closed.append((k, l, vecs[2]))
    print("   %s: supports %d, side supports %d, closed here %d, side supports still open %d"
          % (f, tot, side_tot, clo, side_tot - clo))
    print("      closed (k, l, third vector): %s" % which_closed)
    if f == "input_residual_k6_l6.txt":
        ok = ok and tot == 153 and side_tot == 46
print("# matches" if ok else "# DIFFERS")
