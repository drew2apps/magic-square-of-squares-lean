"""Written by an AI model, not read by a person.

7H-D-chabauty.py -- Chabauty-Coleman on D1: y^2 = H(x) (x = t^2) for the diagonal cone family, k = 4, 5, 6.
NEEDS SAGE (passagemath: `from sage.all__sagemath_schemes import *`); Coleman integrals for odd-degree
hyperelliptic curves over Q_p (Balakrishnan-Bradshaw-Kedlaya as implemented in Sage).  The module
sage.misc.profiler is missing from the modular distribution and is replaced here by a stub (it only times).

Input from the 2-descent (7H-D-descent.py): rank Jac(D1)(Q) <= g - 1, and the classes of the known points
(rational points, and for k = 5, 6 one pair of conjugate points over Q(sqrt2) resp. Q(sqrt3)) are independent
modulo 2, so they generate a subgroup of finite index.

For a good prime p:
  1. Coleman integrals int_{iota P}^{P} omega_j / 2 = int_inf^P omega_j (omega_j = X^j dX / 2Y, j < g) for the known
     rational points P of the monic odd model Y^2 = f1(X), X = c/(x-1), and for the pairs of conjugate quadratic
     points that split in Q_p (sum over the two points, with Y = b(X) for the SAME polynomial b).
     Before that, the characteristic polynomial of Sage's matrix of Frobenius on Monsky-Washnitzer cohomology
     (the input of the integration) is compared with PARI's hyperellcharpoly (independent point count).
  2. The matrix of these vectors must have p-adic rank g - 1; its kernel is the annihilating differential omega.
     Check: omega kills ALL the known classes (more classes than g - 1 are used, so this tests the integrals).
  3. Reduce omega mod p (after scaling it to be primitive).  In a residue disk where omega-bar does not vanish,
     int omega has at most one zero (p >= 3: Strassmann on sum a_m p^(m+1) s^(m+1)/(m+1), a_0 a unit), so the disk
     contains at most one rational point.
  4. A residue disk is CLOSED if (omega-bar does not vanish there and it contains a known rational point: then
     that is its only rational point), or if it is a Weierstrass disk without known point and omega-bar does not
     vanish (its only zero is the Q_p-Weierstrass point, not rational because the factor of f1 is irreducible),
     or if it is NOT ADMISSIBLE: no solution of (C) can reduce into it.  Admissible abscissas x-bar:
       weak conditions (any odd good p):  x-bar, 1 + x-bar, P(t-bar), P(-t-bar) all squares or 0 in F_p
         (a solution has t in Q with 1+t^2, P(t), P(-t) rational squares; see CONE_DIAGONAL.md 7H-D-0);
       strong conditions (p = 3 mod 4):  x-bar is the abscissa of an F_p-point (zeta, eta) of (C) itself on the
         product of the two norm-one groups of F_p(i) (order p+1 each); enumerated for the four sign patterns.
  5. If every disk is closed: a solution lies in the disk of a known rational point and is that point, so
     x = t^2 is in {0, 1, inf} (the other known abscissas -1, 3, 1/3 are not squares): only trivial solutions.
     If moreover #C(F_p) equals the number of known rational points and omega-bar has no zero at all, then
     D1(Q) is exactly the known set (this happens for k = 4, p = 5).

Run from the repository root (about 3 minutes on an idle core):
    python3 -I experiments/research-pairing/seven_cone_diagonal/7H-D-chabauty.py
or with arguments  k p1 p2 ...  for other primes.
"""
import sys
import types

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

_pari = cypari2.Pari()

Rt = PolynomialRing(QQ, 't')
t = Rt.gen()
Rx = PolynomialRing(QQ, 'x')
x = Rx.gen()
QUADS = [x**2 - 6 * x + 1, x**2 - 10 * x + 5, 5 * x**2 - 10 * x + 1, x**2 - 14 * x + 1]
RATX = [QQ(0), QQ(-1), QQ(3), QQ(1) / 3]


def im_pow(n):
    return sum(binomial(n, j) * (-1) ** ((j - 1) // 2) * t**j for j in range(1, n + 1, 2))


def setup(k):
    N = im_pow(2 * k) + (1 + t**2) * im_pow(2 * k - 2)
    P = (1 + t**2) ** k + N
    HH = P * P(-t)
    H = Rx([HH[2 * i] for i in range(2 * k + 1)])
    assert H(1) == 0
    n = 2 * k - 1
    # odd model through x = 1: z = 1/(x-1), fodd(z) = z^(2k) H(1 + 1/z)
    fodd = Rx(sum(H.derivative(j)(1) / factorial(j) * x ** (2 * k - j) for j in range(1, 2 * k + 1)))
    sgn = 1
    if fodd.leading_coefficient() < 0:
        fodd = fodd(-x)
        sgn = -1
    L = fodd.leading_coefficient()
    f1 = None
    for c1 in sorted(ZZ(L).divisors()):
        lead = L / c1**n
        if not lead.is_square():
            continue
        cand = fodd(x / c1) / lead
        if all(co in ZZ for co in cand.coefficients()):
            f1, c = cand, c1
            break
    assert f1 is not None and f1.is_irreducible()
    return dict(k=k, P=P, H=H, f1=f1, c=sgn * c)


def known(d):
    f1, c = d['f1'], d['c']
    rat = []
    for x0 in RATX:
        X = c / (x0 - 1)
        if f1(X).is_square():
            assert d['H'](x0).is_square()
            rat.append((x0, X, f1(X).sqrt()))
    assert f1(0).is_square()
    rat.append(('inf', QQ(0), f1(0).sqrt()))
    quad = []
    for q in QUADS:
        a = Rx((x**2 * q(1 + c / x)).numerator())
        a = a / a.leading_coefficient()
        K = NumberField(a, 'w')
        val = f1(K.gen())
        if val.is_square():
            quad.append((q, a, Rx(val.sqrt().list())))
    return rat, quad


def strong_admissible(k, p):
    """p = 3 mod 4.  For each sign pattern (1, e2, e3): the set of abscissas x-bar (on D1 of pattern e3 = +1;
    for e3 = -1 the abscissa is inverted) of the F_p-points of (C) on N_p x N_p."""
    assert p % 4 == 3
    Fp = GF(p)

    def mul(a, b):
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    def powr(a, n):
        r = (Fp(1), Fp(0))
        for _ in range(n):
            r = mul(r, a)
        return r

    Np = [(a, b) for a in Fp for b in Fp if a * a + b * b == 1]
    assert len(Np) == p + 1
    out = {(e2, e3): set() for e2 in (1, -1) for e3 in (1, -1)}
    for ze in Np:
        for et in Np:
            u = mul(ze, (et[0], -et[1]))  # zeta / eta
            w = mul(ze, et)
            U = mul(u, u)
            V = powr(w, 2 * k)
            a1 = powr(U, k)[1]
            a3 = powr(U, k - 1)[1]
            for e2 in (1, -1):
                for e3 in (1, -1):
                    if a1 + e2 * V[1] + e3 * a3 == 0:
                        if U[0] == -1:
                            xb = 'inf'
                        else:
                            tb = U[1] / (1 + U[0])
                            xb = tb * tb
                        if e3 == -1:
                            xb = 'inf' if xb == 0 else (Fp(0) if xb == 'inf' else 1 / xb)
                        out[(e2, e3)].add(xb)
    return out


def weak_admissible(d, p):
    Fp = GF(p)
    Pp = d['P'].change_ring(Fp)
    out = set(['inf'])
    for xb in Fp:
        if not xb.is_square() or not (1 + xb).is_square():
            continue
        tb = xb.sqrt()
        if Pp(tb).is_square() and Pp(-tb).is_square():
            out.add(xb)
    return out


def chabauty(d, p, prec=12):
    k, f1, c = d['k'], d['f1'], d['c']
    g = (f1.degree() - 1) // 2
    res = dict(k=k, p=p, lines=[], closed_weak=False, closed_strong=None, complete=False)
    say = res['lines'].append
    if p == 2 or ZZ(f1.discriminant()) % p == 0 or ZZ(c) % p == 0:
        say("bad prime")
        return res
    rat, quad = known(d)
    K = Qp(p, prec)
    CK = HyperellipticCurve(f1).change_ring(K)

    def half_int(X, Y):
        v = CK.coleman_integrals_on_basis(CK(K(X), K(-Y)), CK(K(X), K(Y)))
        return [v[i] / 2 for i in range(g)]
    # test of Sage's Frobenius matrix (the input of the Coleman integrals) against PARI's point count
    M_frob, _forms = monsky_washnitzer.matrix_of_frobenius_hyperelliptic(CK)
    cp = M_frob.charpoly()
    ref = _pari.hyperellcharpoly(_pari.Mod(1, p) * _pari(str(f1)))
    agree = []
    for i in range(2 * g + 1):
        dff = cp[i] - K(ZZ(int(_pari.polcoef(ref, i))))
        agree.append(dff.valuation() if dff != 0 else dff.precision_absolute())
    say("characteristic polynomial of Sage's Frobenius matrix = PARI's hyperellcharpoly modulo p^%d" % min(agree))
    res['frob_ok'] = (min(agree) >= prec - 2)
    rows, labels = [], []
    for (x0, X, Y) in rat:
        if ZZ(Y.numerator()) % p == 0 or ZZ(Y.denominator()) % p == 0 or ZZ(X.denominator()) % p == 0:
            say("a known rational point lies in a Weierstrass or infinite disk: prime not used")
            return res
        rows.append(half_int(X, Y))
        labels.append('x=%s' % x0)
    for (q, a, b) in quad:
        rts = a.change_ring(K).roots()
        if len(rts) != 2:
            continue
        if any(b(r).valuation() != 0 or r.valuation() < 0 for (r, _) in rts):
            continue
        v = [0] * g
        for (r, _) in rts:
            w = half_int(r, b(r))
            v = [v[i] + w[i] for i in range(g)]
        rows.append(v)
        labels.append('{%s = 0}' % q)
    minval = min(e.valuation() for row in rows for e in row if e != 0)
    work = prec - minval - 3
    Mi = matrix(ZZ, [[ZZ((e / K(p) ** minval).lift()) % p**work for e in row] for row in rows])
    D_, U_, V_ = Mi.smith_form()
    diag = [D_[i, i] for i in range(min(D_.nrows(), D_.ncols()))]
    vals = [ZZ(e).valuation(p) if e != 0 else work for e in diag]
    rank = len([v for v in vals if v < work // 2])
    say("classes integrated: %s" % ", ".join(labels))
    say("p-adic rank of the matrix of integrals: %d (need g - 1 = %d)" % (rank, g - 1))
    if rank != g - 1:
        return res
    cvec = V_.column(g - 1)
    resid = min([min(ZZ(e).valuation(p), work) if e != 0 else work for e in Mi * cvec])
    say("the kernel vector kills all %d classes modulo p^%d (working precision p^%d)" % (len(rows), resid, work))
    if resid < work - 2:
        return res
    Fp = GF(p)
    Rp = PolynomialRing(Fp, 'X')
    cpol = Rp([Fp(e) for e in cvec])
    if cpol == 0:
        say("kernel vector not primitive")
        return res
    cpol = cpol / cpol.leading_coefficient()
    say("omega-bar = (%s) dX/2Y  (scaled to be monic), factorisation %s" % (cpol, cpol.factor()))
    f1p = f1.change_ring(Fp)
    knownX = {}
    for (x0, X, Y) in rat:
        knownX.setdefault(Fp(X), []).append(x0)
    weak = weak_admissible(d, p)
    strong = strong_admissible(k, p) if p % 4 == 3 else None

    def xbar_of(Xb):
        if Xb == 'inf':
            return Fp(1)
        if Xb == 0:
            return 'inf'
        return 1 + Fp(c) / Xb
    # list of disks: (Xbar, kind, vanishing, number of known points)
    disks = []
    disks.append(('inf', 'W', cpol.degree() < g - 1, 1))
    npts = 1
    for Xb in Fp:
        y2 = f1p(Xb)
        if y2 != 0 and not y2.is_square():
            continue
        van = (cpol(Xb) == 0)
        if y2 == 0:
            npts += 1
            disks.append((Xb, 'W', van, 0))
        else:
            npts += 2
            kn = len(knownX.get(Xb, []))
            disks.append((Xb, '+', van, kn))
            disks.append((Xb, '-', van, kn))
    nknown = 2 * len(rat) + 1
    say("#C(F_p) = %d ; known rational points: %d ; their residue disks are distinct: %s" % (
        npts, nknown, all(len(v) == 1 for v in knownX.values())))
    nvan = len([dk for dk in disks if dk[2]])
    say("residue disks where omega-bar vanishes: %d" % nvan)

    def closed(dk, adm):
        Xb, kind, van, kn = dk
        if not van and kn == 1:
            return True
        if not van and kind == 'W' and kn == 0:
            return True
        return xbar_of(Xb) not in adm
    res['complete'] = (nvan == 0 and npts == nknown and all(len(v) == 1 for v in knownX.values()))
    openw = sorted(set(str(xbar_of(dk[0])) for dk in disks if not closed(dk, weak)))
    res['closed_weak'] = (len(openw) == 0)
    say("weak conditions: %d admissible abscissas mod p; open disks over x-bar in %s -> %s" % (
        len(weak), openw, "ALL DISKS CLOSED" if not openw else "not closed"))
    if strong is not None:
        res['closed_strong'] = {}
        for key in sorted(strong):
            opens = sorted(set(str(xbar_of(dk[0])) for dk in disks if not closed(dk, strong[key])))
            res['closed_strong'][key] = (len(opens) == 0)
            say("strong conditions, signs (1, %+d, %+d): %d admissible abscissas; open disks over x-bar in %s -> %s" % (
                key[0], key[1], len(strong[key]), opens, "ALL DISKS CLOSED" if not opens else "not closed"))
    if res['complete']:
        say("#C(F_p) = number of known points and omega-bar has no zero: D1(Q) is exactly the known set")
    return res


if __name__ == '__main__':
    if len(sys.argv) > 1:
        plan = [(int(sys.argv[1]), [int(a) for a in sys.argv[2:]])]
        expect = {}
    else:
        plan = [(4, [5, 7]), (5, [23, 19, 7]), (6, [13, 11])]
        expect = {(4, 5): 'complete', (4, 7): 'closed', (5, 23): 'closed', (5, 19): 'closed', (6, 13): 'closed',
                  (6, 11): 'closed'}
    ok = True
    print("Written by an AI model, not read by a person.")
    for k, primes in plan:
        d = setup(k)
        rat, quad = known(d)
        print("k = %d: monic odd model of D1: Y^2 = %s ;  X = %s/(x-1)" % (k, d['f1'], d['c']))
        print("  known rational points of D1: x in %s (two points each) and the Weierstrass point x = 1" % (
            [str(r[0]) for r in rat]))
        print("  conjugate pairs of points over quadratic fields: x-polynomials %s" % [str(q[0]) for q in quad])
        for p in primes:
            r = chabauty(d, p)
            print("  p = %d" % p)
            for ln in r['lines']:
                print("    " + ln)
            got_closed = r['closed_weak'] or (r['closed_strong'] is not None and all(r['closed_strong'].values()))
            print("    RESULT k = %d, p = %d: %s" % (k, p, "D1(Q) determined" if r['complete'] else (
                "all sign patterns closed" if got_closed else "not closed at this prime")), flush=True)
            if not r.get('frob_ok', True):
                ok = False
            if (k, p) in expect:
                if expect[(k, p)] == 'complete' and not r['complete']:
                    ok = False
                if expect[(k, p)] == 'closed' and not got_closed:
                    ok = False
    print("# matches" if ok else "# DIFFERS")
