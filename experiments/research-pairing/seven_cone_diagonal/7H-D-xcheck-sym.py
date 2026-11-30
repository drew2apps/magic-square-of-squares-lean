"""Written by an AI model, not read by a person.

7H-D-xcheck-sym.py -- independent check (by sub-agent "conediag") of the two Chabauty steps of the sibling folder
seven_cone_symmetric (7H-S-8: k = 5, curve C1; 7H-S-9: k = 6, curve C2).  NEEDS SAGE (passagemath) and cypari2.
Nothing of the sibling folder is imported or read by this script.

What is shared with the sibling: only Sage's function coleman_integrals_on_basis (there called from the point at
infinity; here always as (1/2) * integral from iota(P) to P between two finite non-Weierstrass points) -- the
Frobenius matrix behind it is compared here with PARI's hyperellcharpoly.  Everything else is separate code:
  * the curves are rebuilt from the Chebyshev recurrence and compared with the polynomials quoted by the coordinator;
  * the annihilator lattice V (saturated, from a Smith normal form) of the known classes, at p = 11, 13, 17;
  * for EVERY residue disk the Coleman integrals lambda_v (v in a basis of V) are expanded as power series in a
    uniformiser (x - x0 at ordinary points, y at Weierstrass points, x^g/y at infinity) to degree 16, with the
    constant term from a Coleman integral to the centre, and the common zeros in the disk are isolated by a
    Newton-polygon / Strassmann recursion (no first-order rule): a ball is discarded when some lambda_v has its
    constant term of strictly smallest valuation; when some lambda_v has Strassmann index 1 its unique zero is
    computed by Newton iteration and the other lambda_w are evaluated there; otherwise the ball is split into p
    sub-balls (depth <= 3).
  * every common zero found is classified: a known rational point, the point at infinity, a Weierstrass point of
    Q_p (not rational: the polynomial is irreducible over Q), for C2 one of the two points with x = 0 on the odd
    model (the points at infinity of the even model, defined over Q(i)), or "unexplained".
The script ends with "# matches" iff at every prime used every disk is decided and the only rational points
allowed are the sibling's sets:  C1(Q) = {inf, (-3,+-1), (0,+-2)},  C2(Q) = {(0,0), (-1,+-2)}.
Part (d): the reduction 7H-S-1..3 is re-derived (exact identities with the residual kept) and the degenerate
components are tested, including the pair sigma = conjugate of pi.

Run from the repository root (about 3 minutes):
    python3 -I experiments/research-pairing/seven_cone_diagonal/7H-D-xcheck-sym.py
"""
import sys
import types
from fractions import Fraction

_m = types.ModuleType('sage.misc.profiler')


class _Profiler:
    def __init__(self, *a, **k):
        pass

    def __call__(self, *a, **k):
        pass

    def clear(self):
        pass


_m.Profiler = _Profiler
sys.modules['sage.misc.profiler'] = _m
from sage.all__sagemath_schemes import *  # noqa: E402,F401,F403
from sage.schemes.hyperelliptic_curves import monsky_washnitzer  # noqa: E402
import cypari2  # noqa: E402
import random as pyrandom  # noqa: E402  (after the Sage import, which shadows `random`)

_pari = cypari2.Pari()
Rx = PolynomialRing(QQ, 'x')
x = Rx.gen()
OK = True
NTERMS = 16
PREC = 18
ACC = 9          # p-adic digits below which a number is treated as non-zero information


def Scheb(n, z):
    a, b = Rx(1), z
    if n == 0:
        return a
    for _ in range(n - 1):
        a, b = b, z * b - a
    return b


def f1(k):
    return 4 + x * Scheb(k - 1, x + 2) ** 2


def val(e):
    return ACC if e == 0 else min(e.valuation(), ACC)


class Disk:
    pass


def series_ordinary(F, g, x0, K):
    """coefficients e[i][m] of omega_i * 2*y0 = sum_m e[i][m] z^m dz at the centre (x0, y0), z = x - x0; exact
    rationals (x0 rational)."""
    PS = PowerSeriesRing(QQ, 'z', default_prec=NTERMS + 2)
    z = PS.gen()
    F0 = F(x0)
    u = PS(F(x0 + Rx.gen())(Rx.gen()) if False else [c for c in F(Rx.gen() + x0).list()]) / F0 - 1
    inv = (1 + u + PS(0).add_bigoh(NTERMS + 1)) ** (-1)
    isq = inv.sqrt()
    out = []
    for i in range(g):
        s = (x0 + z) ** i * isq
        out.append([s[m] for m in range(NTERMS)])
    return out


def lambda_ordinary(F, g, V, x0, y0, consts, K, p):
    """lambda_v(tau) for x = x0 + p tau around (x0, y0); consts[v] = value at the centre."""
    e = series_ordinary(F, g, x0, K)
    polys = []
    for vi, v in enumerate(V):
        co = [consts[vi]]
        for m in range(NTERMS):
            a = sum(K(v[i]) * K(e[i][m]) for i in range(g))
            co.append(a * K(p) ** (m + 1) / (K(m + 1) * 2 * y0))
        polys.append(co)
    return polys


def lambda_weierstrass(F, g, V, xw, K, p):
    """around the Weierstrass point (xw, 0), xw in Z_p: uniformiser y = p tau; value 0 at the centre."""
    PS = PowerSeriesRing(K, 'Y', default_prec=NTERMS // 2 + 2)
    Y = PS.gen()
    Phi = F.change_ring(K)(PolynomialRing(K, 'xi').gen() + xw)   # Phi(xi) = F(xw + xi), Phi(0) = 0
    c = Phi.list()
    xi = PS(0)
    for _ in range(NTERMS // 2 + 3):
        rest = sum(c[j] * xi ** j for j in range(2, len(c)))
        xi = (Y - rest) / c[1] + PS(0).add_bigoh(NTERMS // 2 + 2)
    dxi = xi.derivative()
    polys = []
    for v in V:
        h = sum(K(v[i]) * (xw + xi) ** i for i in range(g)) * dxi      # omega = h(Y) dy, Y = y^2
        co = [K(0)] * (NTERMS + 2)
        for j in range(NTERMS // 2):
            # h_j y^(2j) dy -> h_j y^(2j+1)/(2j+1)
            if 2 * j + 1 < len(co):
                co[2 * j + 1] = h[j] * K(p) ** (2 * j + 1) / K(2 * j + 1)
        polys.append(co)
    return polys


def lambda_infinity(F, g, V, K, p):
    """around infinity: uniformiser z = x^g/y = p tau; omega_i = -Z^(g-1-i) E^(g-2-i) (E + Z E') dz, Z = z^2,
    w = 1/x = Z E(Z), w = Z G(w), G = reversed F."""
    PS = PowerSeriesRing(QQ, 'Z', default_prec=NTERMS // 2 + 2)
    Z = PS.gen()
    n = F.degree()
    G = [F[n - j] for j in range(n + 1)]          # G(w) = sum F[n-j] w^j, G(0) = 1
    w = PS(0)
    for _ in range(NTERMS // 2 + 3):
        w = Z * sum(G[j] * w ** j for j in range(n + 1)) + PS(0).add_bigoh(NTERMS // 2 + 2)
    E = w / Z
    dE = E.derivative()
    polys = []
    Einv = E ** (-1)
    for v in V:
        co = [K(0)] * (NTERMS + 2)
        tot = PS(0)
        for i in range(g):
            ex = g - 2 - i
            term = -(Z ** (g - 1 - i)) * (E ** ex if ex >= 0 else Einv ** (-ex)) * (E + Z * dE)
            for j in range(NTERMS // 2):
                if 2 * j + 1 < len(co):
                    co[2 * j + 1] += K(v[i]) * K(term[j]) * K(p) ** (2 * j + 1) / K(2 * j + 1)
        polys.append(co)
    return polys


def shift(co, t0, K, p):
    """coefficients of sigma -> poly(t0 + p sigma)"""
    R = PolynomialRing(K, 's')
    s = R.gen()
    q = R(co)(t0 + p * s)
    return q.list() + [K(0)]


def evalp(co, t):
    r = 0
    for c in reversed(co):
        r = r * t + c
    return r


def common_zeros(polys, K, p, depth=0, stats=None):
    """returns (list of zeros tau in Z_p, undecided flag). Each returned zero is the unique zero in its ball of a
    lambda_v of Strassmann index 1 at which all the other lambda_w vanish to the working precision."""
    info = []
    for co in polys:
        vs = [val(c) for c in co]
        mn = min(vs)
        if mn >= ACC:
            continue
        N = max(i for i, vv in enumerate(vs) if vv == mn)
        info.append((N, mn, co))
    if not info:
        return [], True
    info.sort(key=lambda t: (t[0], t[1]))
    N, mn, co = info[0]
    if N == 0:
        if stats is not None:
            stats.append(mn)
        return [], False
    if N == 1:
        t = -co[0] / co[1]
        d = [K(j) * co[j] for j in range(1, len(co))]
        for _ in range(8):
            t = t - evalp(co, t) / evalp(d, t)
        assert t.valuation() >= 0
        worst = None
        for co2 in polys:
            e = evalp(co2, t)
            if e != 0 and e.valuation() < ACC:
                worst = e.valuation() if worst is None else min(worst, e.valuation())
        if worst is not None:
            if stats is not None:
                stats.append(worst)
            return [], False
        return [t], False
    if depth >= 3:
        return [], True
    zs, und = [], False
    for t0 in range(p):
        sub = [shift(c2, t0, K, p) for c2 in polys]
        z2, u2 = common_zeros(sub, K, p, depth + 1, stats)
        zs += [t0 + p * zz for zz in z2]
        und = und or u2
    return zs, und


def analyse(name, F, known_pts, r_claim, p, special_x=()):
    """known_pts: affine rational points (x, y) with integer coordinates.  Returns (decided, summary dict)."""
    global OK
    g = (F.degree() - 1) // 2
    assert F.is_monic() and F.is_irreducible() and ZZ(F.discriminant()) % p != 0
    K = Qp(p, PREC)
    CK = HyperellipticCurve(F).change_ring(K)
    lines = []
    # Frobenius matrix against PARI
    Mf, _ = monsky_washnitzer.matrix_of_frobenius_hyperelliptic(CK)
    cp = Mf.charpoly()
    ref = _pari.hyperellcharpoly(_pari.Mod(1, p) * _pari(str(F)))
    agree = min((cp[i] - K(ZZ(int(_pari.polcoef(ref, i))))).valuation() if cp[i] != K(ZZ(int(_pari.polcoef(ref, i))))
                else PREC for i in range(2 * g + 1))
    lines.append("Frobenius matrix: characteristic polynomial = PARI's modulo p^%d" % min(agree, PREC))
    if agree < 10:
        OK = False

    def half(X, Y):
        v = CK.coleman_integrals_on_basis(CK(K(X), -K(Y)), CK(K(X), K(Y)))
        return [v[i] / 2 for i in range(g)]
    xs = sorted(set(P[0] for P in known_pts))
    rows = [half(P[0], P[1]) for P in known_pts if P[1] > 0]
    # comparison with integration from infinity (the sibling's route)
    inf = CK(0, 1, 0)
    d_inf = 0
    try:
        for P in known_pts:
            if P[1] > 0:
                a = CK.coleman_integrals_on_basis(inf, CK(K(P[0]), K(P[1])))
                b = half(P[0], P[1])
                d_inf = max(d_inf, max(ACC + 3 - min((a[i] - b[i]).valuation() if a[i] != b[i] else 99, ACC + 3)
                                       for i in range(g)))
        lines.append("integration from infinity agrees with (1/2) int_{iota P}^{P} modulo p^%d" % (ACC + 3 - d_inf))
    except Exception as e:  # noqa: BLE001
        lines.append("integration from infinity not available here (%s)" % type(e).__name__)
    mv = min(e.valuation() for row in rows for e in row if e != 0)
    work = PREC - mv - 4
    Mi = matrix(ZZ, [[ZZ((e / K(p) ** mv).lift()) % p ** work for e in row] for row in rows])
    D_, U_, V_ = Mi.smith_form()
    diag = [ZZ(D_[i, i]).valuation(p) if D_[i, i] != 0 else work for i in range(min(D_.nrows(), D_.ncols()))]
    rank = len([d for d in diag if d < work // 2])
    lines.append("Coleman vectors of the %d known classes: p-adic rank %d (claimed rank %d); elementary divisors "
                 "p^%s (after removing p^%d)" % (len(rows), rank, r_claim, [d for d in diag if d < work // 2], mv))
    if rank != r_claim:
        OK = False
        return False, lines
    V = [list(V_.column(j)) for j in range(rank, g)]          # saturated basis of the annihilator, dim g - r
    Fp = GF(p)
    Rp = PolynomialRing(Fp, 'X')
    Vb = [Rp([Fp(c) for c in v]) for v in V]
    Vspace = matrix(Fp, [[Fp(c) for c in v] for v in V]).echelon_form()
    lines.append("annihilator V: dimension %d; V mod p (echelon form, coefficients of 1, X, ..., X^%d): %s" % (
        len(V), g - 1, [list(rw) for rw in Vspace.rows()]))
    gcdV = Vb[0]
    for h in Vb[1:]:
        gcdV = gcdV.gcd(h)
    lines.append("common zeros of V mod p: gcd of the polynomials = %s; all vanish at infinity: %s" % (
        gcdV if gcdV.degree() > 0 else 1, all(h.degree() < g - 1 for h in Vb)))
    Fb = F.change_ring(Fp)
    knownmod = {}
    for P in known_pts:
        knownmod.setdefault((Fp(P[0]), Fp(P[1])), []).append(P)
    counts = dict(known=0, weier=0, empty=0, special=0, inf=0, unexplained=0, undecided=0)
    margins = []
    notes = []
    # infinity
    zs, und = common_zeros(lambda_infinity(F, g, V, K, p), K, p, stats=margins)
    if und or len(zs) != 1 or zs[0].valuation() < ACC - 2:
        counts['undecided' if und else 'unexplained'] += 1
        notes.append("infinity: zeros %s" % zs)
    else:
        counts['inf'] += 1
    ndisks = 1
    for x0 in Fp:
        v0 = Fb(x0)
        if v0 == 0:
            ndisks += 1
            xw = [rt for (rt, _) in F.change_ring(K).roots() if Fp(ZZ(rt.lift())) == x0][0]
            zs, und = common_zeros(lambda_weierstrass(F, g, V, xw, K, p), K, p, stats=margins)
            if und or len(zs) != 1 or zs[0].valuation() < ACC - 2:
                counts['undecided' if und else 'unexplained'] += 1
                notes.append("Weierstrass disk x=%s: zeros %s" % (x0, zs))
            else:
                counts['weier'] += 1
            continue
        if not v0.is_square():
            continue
        for sgn in (1, -1):
            ndisks += 1
            yb = sgn * v0.sqrt()
            kn = knownmod.get((x0, yb), [])
            if len(kn) > 1:
                counts['undecided'] += 1
                notes.append("two known points in one disk")
                continue
            if kn:
                X0, Y0 = QQ(kn[0][0]), K(kn[0][1])
                consts = [K(0)] * len(V)
            else:
                X0 = QQ(ZZ(x0))
                if any(Fp(sx) == x0 for sx in special_x):
                    X0 = QQ([sx for sx in special_x if Fp(sx) == x0][0])
                Y0 = K(F(X0)).sqrt()
                if Fp(ZZ(Y0.lift())) != yb:
                    Y0 = -Y0
                hv = half(X0, Y0)
                consts = [sum(K(v[i]) * hv[i] for i in range(g)) for v in V]
            polys = lambda_ordinary(F, g, V, X0, Y0, consts, K, p)
            zs, und = common_zeros(polys, K, p, stats=margins)
            if und:
                counts['undecided'] += 1
                notes.append("disk x=%s y=%s undecided" % (x0, yb))
            elif kn:
                if len(zs) == 1 and zs[0].valuation() >= ACC - 2:
                    counts['known'] += 1
                else:
                    counts['unexplained'] += 1
                    notes.append("disk of known point x=%s: zeros %s" % (kn[0][0], zs))
            else:
                if not zs:
                    counts['empty'] += 1
                elif len(zs) == 1 and X0 in [QQ(s_) for s_ in special_x] and zs[0].valuation() >= ACC - 2:
                    counts['special'] += 1
                else:
                    counts['unexplained'] += 1
                    notes.append("disk x=%s y=%s: common zero at x = %s + p*(%s)" % (x0, yb, X0, zs))
    npts = 1 + sum(1 if Fb(a) == 0 else (2 if Fb(a).is_square() else 0) for a in Fp)
    assert npts == ndisks == sum(counts.values())
    lines.append("#C(F_p) = %d disks: %d contain exactly one common zero, a known rational point; infinity: %d; "
                 "Weierstrass disks whose only common zero is the Q_p-Weierstrass point: %d; disks without common "
                 "zero: %d; disks whose only common zero is the point with x = %s (not rational): %d; unexplained "
                 "common zeros: %d; undecided: %d" % (npts, counts['known'], counts['inf'], counts['weier'],
                                                     counts['empty'], list(special_x), counts['special'],
                                                     counts['unexplained'], counts['undecided']))
    if margins:
        lines.append("largest p-adic valuation at which a disk or ball was discarded: %d (a first-order rule reads "
                     "valuations <= 1 after division of the integrals by p, i.e. <= 2 here)" % max(margins))
    for nt in notes:
        lines.append("   NOTE " + nt)
    decided = (counts['unexplained'] == 0 and counts['undecided'] == 0)
    return decided, lines


def part_d():
    """7H-S-1..3 re-derived: exact identities with the residual kept, and the degenerate components."""
    global OK
    rng = pyrandom.Random(14)

    def toQ(fr):
        fr = Fraction(fr)
        return QQ(fr.numerator) / QQ(fr.denominator)

    class G:
        def __init__(s, a, b=0):
            s.a, s.b = Fraction(a), Fraction(b)

        def __mul__(s, o):
            return G(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)

        def conj(s):
            return G(s.a, -s.b)

        def inv(s):
            n = s.a * s.a + s.b * s.b
            return G(s.a / n, -s.b / n)

        def pw(s, n):
            if n < 0:
                return s.inv().pw(-n)
            r = G(1)
            for _ in range(n):
                r = r * s
            return r
    ncase = 0
    good = True
    for k in (4, 5, 6):
        n = 2 * k - 1
        fk = f1(k)
        for trial in range(40):
            pi = G(rng.randint(-9, 9), rng.randint(-9, 9))
            sg = G(rng.randint(-9, 9), rng.randint(-9, 9))
            if pi.a * pi.b == 0 or sg.a * sg.b == 0:
                continue
            P = pi * pi.conj().inv()
            S = sg * sg.conj().inv()
            Z, W = P * P, S * S
            A, B = P * S, P * S.inv()
            c, s = A.a, A.b
            Bn = B.pw(n)
            for e2 in (1, -1):
                for e3 in (1, -1):
                    R = (Z.pw(k) * W.pw(k)).b + e2 * (Z.pw(k) * W.pw(-(k - 1))).b + e3 * (Z.pw(k - 1) * W.pw(-k)).b
                    imA = A.pw(2 * k).b
                    if e2 == e3:
                        good &= (R == imA + 2 * e2 * c * Bn.b)
                        if c != 0:
                            xx = -4 * s * s
                            # f1(x) = 4 - (Im A^2k / c)^2 ; on R = 0 this is (2 Re B^n)^2
                            good &= (fk(toQ(xx)) == toQ(4 - (imA / c) ** 2))
                            good &= (4 - ((R - imA) / (e2 * c)) ** 2 == 4 * Bn.a ** 2)
                    else:
                        good &= (R == imA + 2 * e2 * s * Bn.a)
                        if s != 0:
                            xx = -4 * c * c
                            good &= (fk(toQ(xx)) == toQ(4 - (imA / s) ** 2))
                            good &= (4 - ((R - imA) / (e2 * s)) ** 2 == 4 * Bn.b ** 2)
                    ncase += 1
    print("(d) reduction 7H-S-1/2 re-derived: relation = Im A^2k + 2 e c Im B^n (equal signs), + 2 e s Re B^n "
          "(opposite); f1(-4s^2) = 4 - (Im A^2k/c)^2, f1(-4c^2) = 4 - (Im A^2k/s)^2: exact on %d cases: %s" % (
              ncase, good))
    OK &= good
    # degenerate component: sigma = conjugate of pi (coprime Gaussian integers of odd norm, equal norms)
    cnt = 0
    for (a, b) in ((2, 1), (3, 2), (4, 1), (5, 2), (6, 1)):
        pi = G(a, b)
        sg = pi.conj()
        P = pi * pi.conj().inv()
        S = sg * sg.conj().inv()
        Z, W = P * P, S * S
        for k in (4, 5, 6):
            for e in (1, -1):
                R = (Z.pw(k) * W.pw(k)).b + e * (Z.pw(k) * W.pw(-(k - 1))).b - e * (Z.pw(k - 1) * W.pw(-k)).b
                cnt += (R == 0)
    print("(d) degenerate component A = 1: sigma = conjugate of pi (pi = 2+i, 3+2i, 4+i, 5+2i, 6+i; coprime "
          "Gaussian integers of odd norm) satisfies relation (E) for the sign patterns (1, e, -e): %d of 30 "
          "cases.  So the sibling's sentence 'none for any two coprime Gaussian integers of odd norm' is false as "
          "written; it holds for coprime NORMS (then pi*sigma is not in Q or iQ), in particular for p != q." % cnt)
    OK &= (cnt == 30)
    for k in (4, 5, 6):
        OK &= (f1(k)(-4) == 4 - 4 * k * k)
    print("(d) f1(-4) = 4 - 4k^2 < 0 for k = 4, 5, 6: checked; x = 0 forces A, B in {+-1, +-i} (roots of unity "
          "of Q(i), n odd): no gap found for primes p != q.")


def main():
    global OK
    print("Written by an AI model, not read by a person.")
    part_d()
    # k = 5, C1
    F5 = f1(5)
    assert F5 == x**9 + 16*x**8 + 106*x**7 + 376*x**6 + 771*x**5 + 920*x**4 + 610*x**3 + 200*x**2 + 25*x + 4
    pts5 = [(-3, 1), (-3, -1), (0, 2), (0, -2)]
    assert all(F5(P[0]) == P[1] ** 2 for P in pts5)
    # k = 6, C2: y^2 = -x f1(x); odd model through x = 0: X = c/x, c = h'(0) = -4
    h = -x * f1(6)
    c = h.derivative()(0)
    n = h.degree()
    Grev = sum(h[i] * x ** (n - i) for i in range(1, n + 1))        # x^n h(1/x)
    F6 = c ** (n - 2) * Grev(x / c)
    Fq = (x**11 - 36*x**10 + 1680*x**9 - 30352*x**8 + 278528*x**7 - 1478656*x**6 + 4857856*x**5 - 10182656*x**4
          + 13631488*x**3 - 11272192*x**2 + 5242880*x - 1048576)
    assert F6 == Fq
    # the point x = -1, y = 2 of C2: X = c/x = 4, Y = y * X^(n/2) / c
    X6 = c / QQ(-1)
    Y6 = 2 * X6 ** (n // 2) / c
    assert (X6, abs(Y6)) == (4, 2048) and F6(4) == 2048 ** 2
    pts6 = [(4, 2048), (4, -2048)]
    assert F6(0) == -2 ** 20
    results = {}
    for (name, F, pts, r, special) in (
            ("k = 5, C1: y^2 = f1(x), genus 4", F5, pts5, 2, ()),
            ("k = 6, C2 (odd model, x = 0 of C2 at infinity), genus 5", F6, pts6, 1, (0,))):
        print(name)
        for p in (11, 13, 17):
            dec, lines = analyse(name, F, pts, r, p, special)
            print("  p = %d" % p)
            for ln in lines:
                print("    " + ln)
            print("    RESULT: %s" % ("every disk decided; rational points = the known ones" if dec
                                      else "NOT decided at this prime"), flush=True)
            results[(name, p)] = dec
    # the sibling's claims: decided at p = 11 and p = 13 for both curves, with the sets of points above
    for (name, p), dec in results.items():
        if p in (11, 13) and not dec:
            OK = False
    print("agreement with the sibling's claims at p = 11, 13 (both curves): %s; third prime p = 17: %s" % (
        all(results[k_] for k_ in results if k_[1] in (11, 13)),
        {k_[0][:5]: results[k_] for k_ in results if k_[1] == 17}))
    print("# matches" if OK else "# DIFFERS")


main()
