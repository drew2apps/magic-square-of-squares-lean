"""Written by an AI model, not read by a person.

7H-S: Chabauty-Coleman for the quotient curves of the symmetric cone supports where the 2-descent bound r is
positive and smaller than the genus g.  NEEDS SAGE PIECES (passagemath: `from sage.all__sagemath_schemes import *`,
Coleman integrals `coleman_integrals_on_basis` on an odd-degree model over Q_p).

For C: y^2 = F(x) (F monic, odd degree 2g+1, integral), a good prime p > 2, known rational points, and r of them
whose classes [P - infinity] are independent (checked in 7H-S_descent.py: independent in L^*/L^*2), with
rank J(Q) <= r from the 2-descent:
  1. M = (int_infinity^{P_j} x^i dx/(2y))_{j,i}; V = saturated Z_p-kernel of M (rank g - r), Vbar = V mod p.
     For v in V put h_v = sum v_i x^i, eta_v = h_v dx/(2y): its Coleman integral vanishes on J(Q).
  2. every residue disk (point Qbar of C(F_p)) is decided:
     (a) Qbar = reduction of a known rational point R, or a Weierstrass point mod p (then F has a root in Z_p there,
         the p-adic Weierstrass point W, on which all integrals vanish), or the point at infinity: if some v in Vbar
         has h_v(x(Qbar)) != 0 (at infinity: v_{g-1} != 0) then eta_v does not vanish at Qbar mod p and the integral
         int_R^P eta_v = unit*z + sum_{m>=1} c_m z^(m+1)/(m+1), z in pZ_p, c_m in Z_p, has the single zero z = 0
         (Strassmann, p odd): R (resp. W, not rational unless F has a rational root there) is the only rational
         point of the disk;
     (b) otherwise: with a lift Q~ = (x0, y0) in C(Q_p) and x = x0 + p t, for every v in V
             int_infinity^P eta_v = c_v + p t h_v(x0)/(2 y0) + (terms in p^2 Z_p),   c_v = sum v_i int_infinity^{Q~} omega_i
         (the term of degree m+1 is c_m (p t)^(m+1)/(m+1), c_m in Z_p, of valuation >= 2 for m >= 1, p odd).  If
         v_p(c_v) <= 0 for some v, or if the congruences  c_v/p + t h_v(x0)/(2 y0) = 0 (mod p), v in a basis of V,
         have no common solution t in F_p, the disk has no rational point.  (This needs g - r >= 2.)
     (c) for C2 the two points above x = infinity of y^2 = -x f1(x) (x = 0 in the odd model; defined over Q(i), not
         rational) differ from the base point by a torsion class of order 2k-1 (7H-S-5), so every integral vanishes
         there; in their disks (p = 1 mod 4) the argument of (a) applies and the only zero is that non-rational point.
  A prime "decides" the curve if all disks are decided; then C(Q) = the known points.  Output: per curve and
  prime, the numbers of disks of each kind and of undecided disks.  Printed facts do not depend on choices.
Self-checks: the integrals of all known points (not only the r used) are annihilated by V; a 5-torsion control.
Run from the repository root:  python3 -I experiments/research-pairing/seven_cone_symmetric/7H-S_chabauty.py
(optional arguments: prefixes of case names, e.g. "k=6", to run one case).
"""
import sys, types
_m = types.ModuleType("sage.misc.profiler")
class _Profiler:
    def __init__(self, *a, **k): pass
    def __call__(self, *a, **k): pass
_m.Profiler = _Profiler
sys.modules["sage.misc.profiler"] = _m          # passagemath lacks this module; it is only used for timing
from sage.all__sagemath_schemes import QQ, ZZ, GF, Qp, PolynomialRing, HyperellipticCurve

R = PolynomialRing(QQ, "x"); x = R.gen()
OK = True

def S(n, z):
    a, b = R(1), z
    if n == 0: return a
    for _ in range(n - 1):
        a, b = b, z * b - a
    return b

def f1(k):
    return 4 + x * S(k - 1, x + 2) ** 2

def odd_model(h, r):
    n = h.degree(); c = h.derivative()(r)
    hs = h(x + r)
    G = sum(hs[i] * x ** (n - i) for i in range(1, n + 1))
    F = c ** (n - 2) * G(x / c)
    assert F.is_monic() and F.degree() == n - 1 and all(co in ZZ for co in F.list())
    def pt(X, Y):
        z = c / (X - r)
        return (z, Y * z ** (n // 2) / c)
    return F, pt

def sat_kernel(M, K, g):
    """saturated Z_p-basis of the kernel of the r x g matrix M over K = Q_p (full pivoting on minimal valuation)"""
    M = [list(row) for row in M]
    r = len(M)
    pivcols = []
    for i in range(r):
        best = None
        for a in range(i, r):
            for c in range(g):
                if c in pivcols or M[a][c] == 0: continue
                val = M[a][c].valuation()
                if val >= M[a][c].precision_absolute() - 4: continue      # zero to the working precision
                if best is None or val < best[0]:
                    best = (val, a, c)
        if best is None:
            return None, "rank of the integral matrix < number of points"
        _, a, c = best
        M[i], M[a] = M[a], M[i]
        inv = 1 / M[i][c]
        M[i] = [e * inv for e in M[i]]
        for a in range(r):
            if a != i:
                fac = M[a][c]
                M[a] = [ea - fac * ei for ea, ei in zip(M[a], M[i])]
        pivcols.append(c)
    basis = []
    for c in range(g):
        if c in pivcols: continue
        v = [K(0)] * g
        v[c] = K(1)
        for i, pc in enumerate(pivcols):
            v[pc] = -M[i][c]
        assert all(e.valuation() >= 0 for e in v if e != 0)
        basis.append(v)
    return basis, None

def chabauty(name, F, pts, gens, p, prec=14, tors=()):
    """returns (decided, text)"""
    g = (F.degree() - 1) // 2
    if F.discriminant().numerator() % p == 0:
        return None, "bad prime"
    K = Qp(p, prec)
    C = HyperellipticCurve(F); Cp = C.change_ring(K)
    inf = Cp(0, 1, 0)
    for P in pts:
        assert P[1] ** 2 == F(P[0])
        assert QQ(P[0]).denominator() % p != 0
    M = [list(Cp.coleman_integrals_on_basis(inf, Cp(P[0], P[1])))[:g] for P in gens]
    V, err = sat_kernel(M, K, g)
    if V is None:
        return None, err
    # self-check: all known points are annihilated
    for P in pts:
        I = list(Cp.coleman_integrals_on_basis(inf, Cp(P[0], P[1])))[:g]
        for v in V:
            s = sum(a * b for a, b in zip(v, I))
            assert s == 0 or s.valuation() >= prec - 6, ("known point not annihilated", name, p, P, s)
    Fp = GF(p)
    Vb = [[Fp(ZZ(e.lift()) if e != 0 else 0) for e in v] for v in V]
    hv = lambda v, x0: sum(v[i] * x0 ** i for i in range(g))
    known = {}
    for P in pts:
        known.setdefault((Fp(P[0]), Fp(P[1])), []).append(P)
    n_known = n_weier = n_empty = n_tors = 0
    undecided = []
    # infinity
    if any(v[g - 1] != 0 for v in Vb): n_known += 1
    else: undecided.append("infinity")
    Fb = F.change_ring(Fp)
    for x0 in Fp:
        val = Fb(x0)
        if val == 0:
            if any(hv(v, x0) != 0 for v in Vb): n_weier += 1
            else: undecided.append("weierstrass x=%s" % x0)
            continue
        if not val.is_square():
            continue
        y0 = val.sqrt()
        for yy in (y0, -y0):
            if (x0, yy) in known:
                if len(known[(x0, yy)]) == 1 and any(hv(v, x0) != 0 for v in Vb): n_known += 1
                else: undecided.append("known point disk x=%s" % x0)
            else:
                xl = ZZ(x0)
                yl = K(F(xl)).sqrt()
                if Fp(ZZ(yl.lift())) != yy: yl = -yl
                I = list(Cp.coleman_integrals_on_basis(inf, Cp(xl, yl)))[:g]
                if any(Fp(xt) == x0 for xt in tors):
                    # (c) the lift (xt, sqrt(F(xt))) is a non-rational point of C(Q_p) with torsion class (proved in
                    # CONE_SYMMETRIC.md 7H-S-5): all integrals vanish there (checked numerically here), so as in (a)
                    assert xl in tors
                    for v in V:
                        s_ = sum(a * b for a, b in zip(v, I))
                        assert s_ == 0 or s_.valuation() >= prec - 6
                    if any(hv(v, x0) != 0 for v in Vb): n_tors += 1
                    else: undecided.append("torsion point disk x=%s" % x0)
                    continue
                ok = False
                sols = None                      # set of t mod p compatible with all v
                for v in V:
                    s = sum(a * b for a, b in zip(v, I))
                    if s != 0 and s.valuation() <= 0:
                        ok = True; break
                    c0 = Fp(0) if s == 0 else Fp(ZZ((s / p).lift()))
                    a0 = sum(Fp(ZZ(v[i].lift()) if v[i] != 0 else 0) * x0 ** i for i in range(g)) / (2 * yy)
                    if a0 == 0:
                        cur = set(Fp) if c0 == 0 else set()
                    else:
                        cur = {-c0 / a0}
                    sols = cur if sols is None else (sols & cur)
                    if not sols:
                        ok = True; break
                if ok: n_empty += 1
                else: undecided.append("empty-looking disk x=%s y=%s" % (x0, yy))
    npts = 1 + sum(1 if Fb(x0) == 0 else (2 if Fb(x0).is_square() else 0) for x0 in Fp)
    assert n_known + n_weier + n_empty + n_tors + len(undecided) == npts
    txt = "p = %d: #C(F_p) = %d disks; %d with exactly one rational point (a known one), %d Weierstrass disks without rational point, %d disks excluded by the congruences (b), %d disks whose only zero is a non-rational torsion point (c), %d undecided %s" % (
        p, npts, n_known, n_weier, n_empty, n_tors, len(undecided), undecided if undecided else "")
    return len(undecided) == 0, txt

def main():
    global OK
    print("Written by an AI model, not read by a person.")
    # control: y^2 = x^5 + 256 (LMFDB 3125.a.3125.1, y^2 + y = x^5 after x -> 4x): (0, 16) is 5-torsion, so all
    # integrals from infinity vanish
    F = x ** 5 + 256
    for p in (7, 11):
        K = Qp(p, 12); Cp = HyperellipticCurve(F).change_ring(K)
        I = list(Cp.coleman_integrals_on_basis(Cp(0, 1, 0), Cp(0, 16)))[:2]
        good = all(e == 0 or e.valuation() >= 6 for e in I)
        OK &= good
        print("control x^5+256, p = %d: integrals to the 5-torsion point (0,16) vanish: %s" % (p, good))
    cases = []
    # k = 4, C1: y^2 = f1 (g = 3, bound 2)
    if "--with-k4" in sys.argv:     # g - r = 1: empty disks cannot be excluded by this method (shown for the record)
        cases.append(("k=4 C1: y^2 = f1(x)", f1(4), [(-3, 1), (-3, -1), (-2, 2), (-2, -2), (0, 2), (0, -2)], [(-3, 1), (0, 2)], 2))
    # k = 5, C1 (g = 4, bound 2)
    cases.append(("k=5 C1: y^2 = f1(x)", f1(5), [(-3, 1), (-3, -1), (0, 2), (0, -2)], [(-3, 1), (0, 2)], 2))
    # k = 6, C2: y^2 = -x f1(x) (g = 5, bound 1), odd model
    F, pt = odd_model(-x * f1(6), 0)
    cases.append(("k=6 C2: y^2 = -x f1(x), odd model (x = 0 at infinity)", F, [pt(-1, 2), pt(-1, -2)], [pt(-1, 2)], 1, (0,)))
    sel = [a for a in sys.argv[1:] if not a.startswith("-")]
    for case in cases:
        name, F, pts, gens, r = case[:5]
        tors = case[5] if len(case) > 5 else ()
        if tors: assert all(not F(t).is_square() for t in tors)
        if sel and not any(name.startswith(t) for t in sel): continue
        g = (F.degree() - 1) // 2
        print("%s; F = %s; genus %d, rank (2-descent bound, attained) %d; known affine points %s" % (name, F, g, r, pts))
        ndec = 0
        for p in (11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61):
            if p < 2 * g + 1: continue
            dec, txt = chabauty(name, F, pts, gens, p, tors=tors)
            print("   " + txt)
            if dec:
                ndec += 1
            sys.stdout.flush()
            if ndec >= 2: break
        print("   => %s" % ("C(Q) = known points (decided at %d prime(s))" % ndec if ndec else "NOT decided at the primes tried"))
        OK &= ndec >= 1
    print("# matches" if OK else "# DIFFERS")

main()
