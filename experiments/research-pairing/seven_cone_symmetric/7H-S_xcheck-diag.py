"""Written by an AI model, not read by a person.

7H-S_xcheck-diag: independent check (own code; nothing imported from seven_cone_diagonal) of the sibling agent's
claims 7H-D-0, 7H-D-2, 7H-D-3, 7H-D-4 for the diagonal supports (k,-k),(k,k),(k-1,-(k-1)), k = 4, 5, 6.
NEEDS SAGE PIECES (passagemath; Coleman integrals).  The Selmer bounds (rank Jac(D1) <= g-1) are NOT recomputed.

What is recomputed from the problem:
 (1) the polynomials N_+, N_-, P, H from Im(1+it)^n; the identities  P(t)P(-t) = H(t^2) = (1+t^2)^(2k) - N_+^2,
     (1+t^2)^k -+ (-1)^k N_-(t) = t^(2k) P(+-1/t)  [the sibling's text writes the sign of even k for all k; for
     odd k the two factors are exchanged, which changes nothing],  H_-(x) = x^(2k) H_+(1/x);  exact test of the reduction on random
     norm-one zeta, eta in Q(i) ("with the left side R of (C) kept");
 (2) the monic odd model (x = 1 at infinity), the known rational points, the quadratic points (they lie on D1),
     Coleman integrals of their classes at the primes used, the p-adic rank of the matrix, the kernel omega-bar,
     its zeros on D1(F_p), the list of residue disks;
 (3) admissible abscissas, directly: weak form per sign pattern (t-bar in P^1(F_p): 1+t^2 and (1+t^2)^k +- N_e3(t)
     squares or 0; abscissa t^2 for e3 = +1, 1/t^2 for e3 = -1; t-bar = infinity always allowed), and strong form
     for p = 3 mod 4 (all (zeta, eta) in the norm-one group of F_(p^2), squared, with U = (zeta/eta)^2,
     V = (zeta eta)^(2k)); for p = 1 mod 4 the F_p-points of (C) on the split torus are enumerated only to test
     "strong subset of weak" (reduction of zeta is not defined when p divides its denominator; the weak form does
     not need it);
 (4) the verdict per (k, p): every disk is closed by (a) one known point and omega-bar != 0, (b) Weierstrass disk
     and omega-bar != 0, or (c) abscissa not admissible (weak, or weak and strong) -- for all four sign patterns.
The claims of the sibling's 7H-D-chabauty.txt (rank, omega-bar, #D1(F_p), number of vanishing disks, counts of
admissible abscissas, verdicts) are hard-coded below as EXPECT and compared.  Last line `# matches` iff all agree.
Run from the repository root:  python3 -I experiments/research-pairing/seven_cone_symmetric/7H-S_xcheck-diag.py
"""
import sys, types, random
from fractions import Fraction as Fr
_m = types.ModuleType("sage.misc.profiler")
class _Profiler:
    def __init__(self, *a, **k): pass
    def __call__(self, *a, **k): pass
_m.Profiler = _Profiler
sys.modules["sage.misc.profiler"] = _m
from sage.all__sagemath_schemes import QQ, ZZ, GF, Qp, PolynomialRing, HyperellipticCurve, NumberField, binomial

Rt = PolynomialRing(QQ, "t"); t = Rt.gen()
Rx = PolynomialRing(QQ, "x"); x = Rx.gen()
OK = True
PREC = 14
CVAL = {4: 16, 5: -16, 6: 24}          # the sibling's coordinate X = c/(x-1) (a choice of coordinate, checked below)
RATX = [QQ(0), QQ(-1), QQ(3), QQ(1) / 3]
QUADS = [x**2 - 6*x + 1, x**2 - 10*x + 5, 5*x**2 - 10*x + 1, x**2 - 14*x + 1]
# sibling's claims: (k,p) -> (rank, monic omega-bar coefficients low..high, #C(F_p), vanishing disks,
#                             weak count, strong count or None, closed by weak, closed (final))
EXPECT = {
    (4, 5):  (2, [4, 3, 1], 11, 0, 3, None, True, True),
    (4, 7):  (2, [5, 6, 1], 15, 4, 3, 2, True, True),
    (5, 23): (3, [21, 11, 11, 1], 25, 2, 4, 4, True, True),
    (5, 19): (3, [2, 15, 16, 1], 33, 0, 6, 2, False, True),
    (5, 7):  (3, [0, 1, 1, 1], 13, 6, 3, 3, False, False),
    (6, 13): (4, [10, 0, 8, 4, 1], 17, 0, 5, None, True, True),
    (6, 11): (4, [6, 6, 5, 3, 1], 23, 4, 4, 2, False, True),
}

def imp(n):
    return sum(binomial(n, j) * (-1) ** ((j - 1) // 2) * t**j for j in range(1, n + 1, 2))

def setup(k):
    global OK
    Np = imp(2*k) + (1 + t**2) * imp(2*k - 2)
    Nm = imp(2*k) - (1 + t**2) * imp(2*k - 2)
    P = (1 + t**2)**k + Np
    HH = P * P(-t)
    ok = HH == (1 + t**2)**(2*k) - Np**2 and all(HH[j] == 0 for j in range(1, 4*k, 2))
    H = Rx([HH[2*j] for j in range(2*k + 1)])
    HHm = (1 + t**2)**(2*k) - Nm**2
    Hm = Rx([HHm[2*j] for j in range(2*k + 1)])
    rev = lambda f, d: Rt([f[d - j] for j in range(d + 1)])
    # (1+t^2)^k + N_-(t) = t^(2k) P(-1/t),  (1+t^2)^k - N_-(t) = t^(2k) P(1/t)
    sg = (-1)**k                       # (1+t^2)^k - sg*N_-(t) = t^(2k) P(1/t),  (1+t^2)^k + sg*N_-(t) = t^(2k) P(-1/t)
    ok &= (1 + t**2)**k - sg*Nm == rev(P, 2*k) and (1 + t**2)**k + sg*Nm == rev(P(-t), 2*k)
    slip = not ((1 + t**2)**k - Nm == rev(P, 2*k))     # the sibling's text has the sign of even k for all k
    ok &= Hm == Rx([H[2*k - j] for j in range(2*k + 1)])
    ok &= H(1) == 0 and (H // (x - 1)).is_irreducible() and H.degree() == 2*k
    c = QQ(CVAL[k])
    lam2 = H.derivative()(1) * c
    ok &= lam2.is_square()
    lam = lam2.sqrt()
    hs = H(x + 1)
    F = sum(hs[j] * c**j * x**(2*k - j) for j in range(1, 2*k + 1)) / lam2      # X^(2k) H(1 + c/X) / lam^2
    ok &= F.is_monic() and F.degree() == 2*k - 1 and all(co in ZZ for co in F.list()) and F.is_irreducible()
    OK &= bool(ok)
    return dict(k=k, Np=Np, Nm=Nm, P=P, H=H, F=F, c=c, lam=lam, ok=bool(ok), slip=slip)

# ---- exact test of the reduction (C) -> D1, with the left side R of (C) kept
class G:
    def __init__(s, a, b=0): s.a, s.b = Fr(a), Fr(b)
    def __mul__(s, o): return G(s.a*o.a - s.b*o.b, s.a*o.b + s.b*o.a)
    def inv(s): n = s.a*s.a + s.b*s.b; return G(s.a/n, -s.b/n)
    def conj(s): return G(s.a, -s.b)
    def __pow__(s, n):
        r = G(1)
        for _ in range(n): r = r * s
        return r

def reduction_test(d, rng, ncases):
    """for random norm-one zeta, eta: with U = (zeta/eta)^2, V = (zeta eta)^(2k), t = Im U/(1+Re U),
    R = e1 Im U^k + e2 Im V + e3 Im U^(k-1):
       (1+t^2)^k (R - e2 Im V) = N_e3(t);   1 + t^2 = square;   ((1+t^2)^k Re V)^2 = (1+t^2)^(2k) - ((1+t^2)^k Im V)^2;
       with V1 = (zeta eta)^k: (Re V1 +- Im V1)^2 = 1 +- Im V."""
    k = d["k"]; good = True; n = 0
    while n < ncases:
        a = G(rng.randrange(1, 12), rng.randrange(1, 12)); b = G(rng.randrange(1, 12), rng.randrange(1, 12))
        ze = a * a.conj().inv(); et = b * b.conj().inv()
        u = ze * et.inv(); w = ze * et
        U = u * u; V = w ** (2*k); V1 = w ** k
        if U.a == -1: continue
        tt = U.b / (1 + U.a)
        from math import isqrt
        q = 1 + tt*tt
        good &= isqrt(q.numerator)**2 == q.numerator and isqrt(q.denominator)**2 == q.denominator
        for e3, N in ((1, d["Np"]), (-1, d["Nm"])):
            Nt = sum(Fr(int(N[j].numerator()), int(N[j].denominator())) * tt**j for j in range(N.degree() + 1))
            good &= q**k * ((U**k).b + e3 * (U**(k-1)).b) == Nt
        good &= (V1.a + V1.b)**2 == 1 + V.b and (V1.a - V1.b)**2 == 1 - V.b and V.a**2 + V.b**2 == 1
        n += 1
    return good, n

# ---- p-adic linear algebra
def elim(M, K, g, prec):
    """full pivoting on minimal valuation; returns (rank, saturated kernel basis)"""
    M = [list(r) for r in M]
    piv = []
    rows = list(range(len(M)))
    i = 0
    while i < len(M):
        best = None
        for a in range(i, len(M)):
            for c in range(g):
                e = M[a][c]
                if c in piv or e == 0 or e.valuation() >= prec - 5: continue
                if best is None or e.valuation() < best[0]: best = (e.valuation(), a, c)
        if best is None: break
        _, a, c = best
        M[i], M[a] = M[a], M[i]
        inv = 1 / M[i][c]
        M[i] = [e * inv for e in M[i]]
        for a in range(len(M)):
            if a != i:
                fac = M[a][c]
                M[a] = [ea - fac * ei for ea, ei in zip(M[a], M[i])]
        piv.append(c); i += 1
    basis = []
    for c in range(g):
        if c in piv: continue
        v = [K(0)] * g; v[c] = K(1)
        for j, pc in enumerate(piv): v[pc] = -M[j][c]
        basis.append(v)
    return len(piv), basis

def hensel_roots(q, p, K):
    Fp = GF(p); out = []
    qp = q.change_ring(Fp); dq = q.derivative()
    for r in Fp:
        if qp(r) == 0 and dq.change_ring(Fp)(r) != 0:
            z = K(ZZ(r))
            for _ in range(8): z = z - q(z) / dq(z)
            out.append(z)
    return out

# ---- admissible abscissas, from the problem
def weak_sets(d, p):
    """per e3: set of D1-abscissas (elements of F_p or 'inf') allowed by the three square conditions"""
    Fp = GF(p); k = d["k"]; out = {}
    for e3, N in ((1, d["Np"]), (-1, d["Nm"])):
        Nb = N.change_ring(Fp); s = set()
        s.add("inf" if e3 == 1 else Fp(0))                         # t-bar = infinity
        for tb in Fp:
            q = 1 + tb*tb
            if not q.is_square(): continue
            if not (q**k + Nb(tb)).is_square() or not (q**k - Nb(tb)).is_square(): continue
            xb = tb*tb
            if e3 == -1: xb = "inf" if xb == 0 else 1/xb
            s.add(xb)
        out[e3] = s
    return out

def strong_sets(k, p):
    """per (e2, e3): D1-abscissas of the F_p-points of (C) on (norm-one group of F_p[i])^2, U = (zeta/eta)^2,
    V = (zeta eta)^(2k).  For p = 3 mod 4 this is the full reduction of T(Q)^2; for p = 1 mod 4 only the solutions
    whose zeta, eta are p-integral.  Points with 1 + Re U = 0 and Im U != 0 (p = 1 mod 4 only) do not occur on the
    circle; U = -1 gives t = infinity."""
    mul = lambda a, b: ((a[0]*b[0] - a[1]*b[1]) % p, (a[0]*b[1] + a[1]*b[0]) % p)
    def pw(a, n):
        r = (1, 0)
        for _ in range(n): r = mul(r, a)
        return r
    T = [(a, b) for a in range(p) for b in range(p) if (a*a + b*b - 1) % p == 0]
    assert len(T) == (p + 1 if p % 4 == 3 else p - 1)
    Fp = GF(p)
    out = {(e2, e3): set() for e2 in (1, -1) for e3 in (1, -1)}
    for ze in T:
        for et in T:
            u = mul(ze, (et[0], (-et[1]) % p)); w = mul(ze, et)
            U = mul(u, u); V = pw(w, 2*k)
            a1 = pw(U, k)[1]; a3 = pw(U, k - 1)[1]
            if (1 + U[0]) % p == 0:
                xb = "inf"                                        # U = -1 (then Im U = 0)
            else:
                tb = Fp(U[1]) / Fp(1 + U[0]); xb = tb*tb
            for e2 in (1, -1):
                for e3 in (1, -1):
                    if (a1 + e2*V[1] + e3*a3) % p == 0:
                        y = xb
                        if e3 == -1: y = "inf" if xb == 0 else (Fp(0) if xb == "inf" else 1/xb)
                        out[(e2, e3)].add(y)
    return out

def analyse(d, p):
    global OK
    k, F, c, lam, H = d["k"], d["F"], d["c"], d["lam"], d["H"]
    g = k - 1
    assert F.discriminant() % p != 0 and c.numerator() % p != 0
    K = Qp(p, PREC); Fp = GF(p)
    Cp = HyperellipticCurve(F).change_ring(K); inf = Cp(0, 1, 0)
    integ = lambda X, Y: list(Cp.coleman_integrals_on_basis(inf, Cp(X, Y)))[:g]
    rows = []; names = []; knownX = {}
    for x0 in RATX:
        if not H(x0).is_square(): continue
        X = c / (x0 - 1); Y = H(x0).sqrt() * X**k / lam
        assert Y**2 == F(X)
        rows.append(integ(X, Y)); names.append("x=%s" % x0)
        knownX.setdefault(Fp(X), []).append(x0)
    Y0 = F(0).sqrt(); assert Y0**2 == F(0)                          # x = infinity
    rows.append(integ(QQ(0), Y0)); names.append("x=inf"); knownX.setdefault(Fp(0), []).append("inf")
    nrat = len(rows)
    quad_on_curve = []
    for q in QUADS:
        Kq = NumberField(q, "w"); w = Kq.gen()
        val = H(w)
        if not val.is_square(): continue
        quad_on_curve.append(str(q))
        sq = val.sqrt(); s0, s1 = sq.list()
        rts = hensel_roots(q, p, K)
        if len(rts) != 2: continue
        try:
            tot = [K(0)] * g
            for r in rts:
                if (r - 1).valuation() > 0: raise ValueError
                X = c / (r - 1); Y = (s0 + s1 * r) * X**k / lam
                assert (Y**2 - F(X)).valuation() >= PREC - 4
                I = integ(X, Y)
                tot = [a + b for a, b in zip(tot, I)]
            rows.append(tot); names.append("{%s}" % q)
        except (ValueError, NotImplementedError, ArithmeticError):
            pass
    rank, ker = elim(rows, K, g, PREC)
    res = dict(rank=rank, names=names, quad=quad_on_curve)
    if len(ker) != 1:
        res["fail"] = "kernel of dimension %d" % len(ker); return res
    v = ker[0]
    for r in rows:                                                  # the kernel kills every class used
        s = sum(a * b for a, b in zip(v, r))
        assert s == 0 or s.valuation() >= PREC - 6
    vb = [Fp(ZZ(e.lift()) if e != 0 else 0) for e in v]
    top = max(j for j in range(g) if vb[j] != 0)
    mon = [e / vb[top] for e in vb]
    om = lambda X: sum(mon[j] * X**j for j in range(g))
    Fb = F.change_ring(Fp)
    disks = [("inf", "W", top < g - 1, 1)]
    for Xb in Fp:
        y2 = Fb(Xb)
        if y2 != 0 and not y2.is_square(): continue
        van = om(Xb) == 0
        kn = len(knownX.get(Xb, []))
        if y2 == 0: disks.append((Xb, "W", van, kn))
        else: disks += [(Xb, "+", van, kn), (Xb, "-", van, kn)]
    def xbar(Xb):
        if Xb == "inf": return Fp(1)
        if Xb == 0: return "inf"
        return 1 + Fp(c) / Xb
    def closed(dk, adm):
        Xb, kind, van, kn = dk
        if not van and kn == 1 and kind != "W": return True         # (a)
        if not van and kind == "W" and (kn == 0 or Xb == "inf"): return True   # (b); x = 1 is the rational W-point
        return xbar(Xb) not in adm                                  # (c)
    weak = weak_sets(d, p)
    strong = strong_sets(k, p)
    res.update(omega=[int(e) for e in mon], npts=len(disks), nvan=sum(1 for dk in disks if dk[2]),
               distinct=all(len(vv) == 1 for vv in knownX.values()), nknown=2 * nrat + 1,
               weak_count={e3: len(s) for e3, s in weak.items()},
               weak_same=(weak[1] == weak[-1]),
               strong_count=sorted(set(len(s) for s in strong.values())),
               strong_in_weak=all(strong[(e2, e3)] <= weak[e3] for (e2, e3) in strong))
    res["open_weak"] = {e3: sorted(set(str(xbar(dk[0])) for dk in disks if not closed(dk, weak[e3]))) for e3 in (1, -1)}
    if p % 4 == 3:
        res["open_strong"] = {key: sorted(set(str(xbar(dk[0])) for dk in disks if not closed(dk, strong[key] & weak[key[1]])))
                              for key in strong}
    res["closed_weak"] = all(not o for o in res["open_weak"].values())
    res["closed"] = res["closed_weak"] or (p % 4 == 3 and all(not o for o in res["open_strong"].values()))
    res["complete"] = res["nvan"] == 0 and res["npts"] == res["nknown"] and res["distinct"]
    # which known-point disks have omega-bar = 0 (information)
    res["van_known"] = sorted(str(xbar(dk[0])) for dk in disks if dk[2] and dk[3] and dk[1] != "-")
    return res

def main():
    global OK
    print("Written by an AI model, not read by a person.")
    rng = random.Random(20261129)
    for k in (4, 5, 6):
        d = setup(k)
        good, n = reduction_test(d, rng, 60)
        OK &= good
        print("k = %d: identities for N_+, N_-, P, H and the symmetry t -> 1/t (e3 -> -e3): %s; odd model X = %s/(x-1) monic, integral, irreducible: %s; reduction (C) -> (1+t^2, P(t), P(-t), D1) exact on %d random (zeta, eta): %s"
              % (k, d["ok"], d["c"], d["ok"], n, good))
        print("   F = %s" % d["F"])
        print("   sign in the symmetry: (1+t^2)^k - (%+d) N_-(t) = t^(2k) P(1/t); the sibling's formula (sign +1 for all k) is %s for this k (harmless: P(1/t) and P(-1/t) are exchanged)"
              % ((-1)**k, "wrong" if d["slip"] else "right"))
        for (kk, p) in sorted(EXPECT):
            if kk != k: continue
            r = analyse(d, p)
            ex = EXPECT[(k, p)]
            if "fail" in r:
                print("   p = %d: FAILED: %s" % (p, r["fail"])); OK = False; continue
            print("   p = %d: classes integrated: %s; quadratic polynomials whose points lie on D1: %s" % (p, ", ".join(r["names"]), r["quad"]))
            print("      p-adic rank %d (need %d); omega-bar monic, coefficients low..high %s; #D1(F_p) = %d; known points %d in distinct disks: %s; disks with omega-bar = 0: %d (of which with a known point, by x-bar: %s)"
                  % (r["rank"], k - 2, r["omega"], r["npts"], r["nknown"], r["distinct"], r["nvan"], r["van_known"]))
            print("      weak admissible abscissas: %d for e3 = +1, %d for e3 = -1, same set: %s; strong set sizes over the 4 patterns: %s (%s); strong subset of weak: %s"
                  % (r["weak_count"][1], r["weak_count"][-1], r["weak_same"], r["strong_count"],
                     "full reduction, p = 3 mod 4" if p % 4 == 3 else "p-integral solutions only, p = 1 mod 4; not used for closing", r["strong_in_weak"]))
            print("      open disks, weak: %s%s" % (r["open_weak"], ("; weak and strong: %s" % {("%+d%+d" % kk2): v for kk2, v in sorted(r["open_strong"].items())}) if p % 4 == 3 else ""))
            print("      VERDICT k = %d, p = %d: closed by weak conditions: %s; closed: %s; D1(Q) fully determined: %s"
                  % (k, p, r["closed_weak"], r["closed"], r["complete"]))
            agree = (r["rank"] == ex[0] and r["omega"] == ex[1] and r["npts"] == ex[2] and r["nvan"] == ex[3]
                     and r["weak_count"][1] == ex[4] and (ex[5] is None or r["strong_count"] == [ex[5]])
                     and r["closed_weak"] == ex[6] and r["closed"] == ex[7] and r["distinct"] and r["weak_same"] and r["strong_in_weak"])
            print("      agreement with the sibling's claims for (k, p) = (%d, %d): %s" % (k, p, agree))
            OK &= agree
            sys.stdout.flush()
    print("# matches" if OK else "# DIFFERS")

main()
