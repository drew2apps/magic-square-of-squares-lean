"""Written by an AI model (z50), not read by a person.

z50: Jacobian arithmetic (Cantor) for Y^2 = f(X), f monic of odd degree 2g+1, over Q (exact) and over F_p,
relation search in J(F_p) by meet-in-the-middle, and the p-adic logarithm of points of the kernel of reduction
J^1(Q_p) computed WITHOUT Frobenius and without any Coleman-integration library:
    E = sum P_i - d*oo with all P_i in the residue disk of oo; t = X^g/Y is a uniformizer at oo;
    log(E)_j = sum_i F_j(t(P_i)),  F_j(t) = int_oo omega_j,  omega_j = X^j dX/(2Y)  (j = 0..g-1);
    the power sums sum_i t(P_i)^m are read off the characteristic polynomial of t on Q[X]/(u_E),
    computed exactly over Q (resultant), then reduced mod p^M (Newton's identities, no division).
All of this is exact rational arithmetic except the final p-adic truncation, whose error is bounded explicitly.
"""
import cypari2
pari = cypari2.Pari()
try:
    pari.allocatemem(3 * 10**9)
except Exception:
    pass
P = pari

X = pari('x')

class Jac:
    def __init__(self, f, p=None):
        self.f = pari(f) if p is None else pari(f) * pari.Mod(1, p)
        self.p = p
        self.n = int(pari.poldegree(self.f))
        self.g = (self.n - 1) // 2
        self.zero = (pari(1) if p is None else pari.Mod(1, p) * X**0, pari(0) if p is None else pari.Mod(0, p) * X**0)

    def _mon(self, a):
        return a / pari.pollead(a)

    def reduce(self, u, v):
        f, g = self.f, self.g
        u = self._mon(u)
        v = v % u
        while pari.poldegree(u) > g:
            u2 = pari.divrem(f - v * v, u)
            assert u2[1] == 0
            u = self._mon(u2[0])
            v = (-v) % u
        return (u, v)

    def add(self, D1, D2):
        u1, v1 = D1
        u2, v2 = D2
        f = self.f
        r = pari.gcdext(u1, u2)
        e1, e2, d0 = r[0], r[1], r[2]
        lc = pari.pollead(d0)
        e1, e2, d0 = e1 / lc, e2 / lc, d0 / lc
        if pari.poldegree(d0) == 0:
            u = u1 * u2
            v = (e1 * u1 * v2 + e2 * u2 * v1) % u
            return self.reduce(u, v)
        r2 = pari.gcdext(d0, v1 + v2)
        c1, c2, d = r2[0], r2[1], r2[2]
        if d == 0:
            # v1 + v2 = 0 and d0 = gcd: cancellation
            c1, c2, d = pari(1) * X**0, pari(0) * X**0, d0
        lc = pari.pollead(d)
        c1, c2, d = c1 / lc, c2 / lc, d / lc
        s1, s2, s3 = c1 * e1, c1 * e2, c2
        u = pari.divrem(u1 * u2, d * d)
        assert u[1] == 0
        u = u[0]
        num = s1 * u1 * v2 + s2 * u2 * v1 + s3 * (v1 * v2 + f)
        q = pari.divrem(num, d)
        assert q[1] == 0
        v = q[0] % u
        return self.reduce(u, v)

    def neg(self, D):
        return (D[0], -D[1])

    def mul(self, n, D):
        if n < 0:
            return self.mul(-n, self.neg(D))
        R = self.zero
        Q = D
        while n:
            if n & 1:
                R = self.add(R, Q)
            n >>= 1
            if n:
                Q = self.add(Q, Q)
        return R

    def is_zero(self, D):
        return pari.poldegree(D[0]) == 0

    def key(self, D):
        u, v = D
        return (tuple(int(pari.lift(c)) for c in pari.Vec(u)), tuple(int(pari.lift(c)) for c in pari.Vec(v)) if v != 0 else ())

    def on_curve(self, D):
        u, v = D
        return pari.divrem(self.f - v * v, u)[1] == 0

def point_divisor(J, X0, Y0):
    return (X - X0, pari(Y0) * X**0)

def pair_divisor(J, u, Xa, Ya, nfpol):
    """u: monic quadratic over Q, roots X = Xa (a polmod) with Y = Ya (polmod in the same field);
    v = line through the two conjugate points, v(X) = a + b X with rational a, b"""
    # Ya = a + b Xa in Q(sqrt d): solve
    Xl, Yl = pari.lift(Xa), pari.lift(Ya)
    # express in basis 1, y of the quadratic field: Xa = x0 + x1 y, Ya = y0 + y1 y; b = y1/x1, a = y0 - b x0
    x0, x1 = pari.polcoef(Xl, 0, 'y'), pari.polcoef(Xl, 1, 'y')
    y0, y1 = pari.polcoef(Yl, 0, 'y'), pari.polcoef(Yl, 1, 'y')
    b = y1 / x1
    a = y0 - b * x0
    D = (u, a + b * X)
    assert J.on_curve(D)
    return D

def reduce_mod_p(D, p):
    u, v = D
    for c in list(pari.Vec(u)) + (list(pari.Vec(v)) if v != 0 else []):
        assert pari.valuation(pari.denominator(c), p) == 0, "not p-integral"
    return (u * pari.Mod(1, p), v * pari.Mod(1, p))

def find_relations(Jp, gens, B, want=None):
    """all relations sum c_i gens_i = 0 in J(F_p) with |c_i| <= B (c != 0), by meet in the middle"""
    r = len(gens)
    mult = []
    for G in gens:
        row = {}
        Q = Jp.zero
        row[0] = Jp.zero
        for m in range(1, B + 1):
            Q = Jp.add(Q, G)
            row[m] = Q
            row[-m] = Jp.neg(Q)
        mult.append(row)
    h = (r + 1) // 2
    import itertools
    rng = range(-B, B + 1)
    table = {}
    for cs in itertools.product(rng, repeat=h):
        S = Jp.zero
        for i, c in enumerate(cs):
            if c:
                S = Jp.add(S, mult[i][c])
        table.setdefault(Jp.key(S), []).append(cs)
    rels = []
    for cs in itertools.product(rng, repeat=r - h):
        S = Jp.zero
        for i, c in enumerate(cs):
            if c:
                S = Jp.add(S, mult[h + i][c])
        k = Jp.key(Jp.neg(S))
        for c1 in table.get(k, []):
            c = tuple(c1) + tuple(cs)
            if any(c):
                rels.append(c)
    return rels

def order_in(Jp, G, N):
    """order of G given that N*G = 0"""
    n = N
    for q, e in zip(*[list(map(int, v)) for v in pari.factor(N)]):
        for _ in range(e):
            if Jp.is_zero(Jp.mul(n // q, G)):
                n //= q
            else:
                break
    assert Jp.is_zero(Jp.mul(n, G))
    return n

# ------------------------------------------------------------------ logarithm on J^1 via oo
def infinity_expansions(f, g, M):
    """exact rational series: w = 1/X as series in t (t = X^g/Y), then omega_j = (series) dt, and
    F_j(t) = int_0^t omega_j, returned as lists of coefficients a[j][m] (coefficient of t^m), m <= M."""
    t = pari('t')
    n = 2 * g + 1
    # F(w) = w^n f(1/w) = 1 + a_{n-1} w + ... + a_0 w^n ;  t^2 = X^(2g)/Y^2 = X^(2g)/f(X) = w / F(w)
    Fw = pari.substpol(pari.polrecip(f), 'x', pari('w'))   # polrecip gives w^n f(1/w)
    # solve w = t^2 F(w) iteratively as a power series in t
    prec = M + 4
    w = t**2 + pari("O(t^%d)" % (prec + 2))
    for _ in range(prec):
        w = t**2 * pari.subst(Fw, 'w', w)
    # X = 1/w, Y = X^g / t ; dX = -dw/w^2 ; omega_j = X^j dX / (2Y) = -t w^(g-j-2) dw / 2
    dw = pari.deriv(w, 't')
    out = []
    for j in range(g):
        om = -t * w**(g - j - 2) * dw / 2
        Fj = pari.intformal(om, 't')
        coeffs = [pari.polcoef(pari.truncate(Fj), m, 't') for m in range(0, M + 1)]
        out.append(coeffs)
    return out

def charpoly_t(D, g):
    """characteristic polynomial of t = X^g / Y on the points of D = (u, v): prod (T - t_i), exact over Q"""
    u, v = D
    T = pari('T')
    num = pari.polresultant(u, T * v - X**g, 'x')
    den = pari.polresultant(u, v + 0 * X, 'x')
    chi = num / den
    chi = chi / pari.pollead(chi)
    return chi

def log_J1(D, g, p, K, expansions):
    """p-adic log of D in J^1 (all points in the residue disk of oo), returned mod p^K as a list of rationals
    (integers mod p^K / p^... ). Exact power sums, truncated. Returns (logvec, nu) where nu = min valuation of t_i."""
    # all points of D must lie in the residue disk of infinity: roots of u of negative valuation
    u = D[0]
    du = int(pari.poldegree(u))
    cu = [pari.polcoef(u, i) for i in range(du + 1)]
    assert cu[0] != 0
    # w = 1/X: elementary symmetric functions of the w_i are cu[k]/cu[0] up to sign
    wv = [pari.valuation(cu[k] / cu[0], p) if cu[k] != 0 else 10**9 for k in range(1, du + 1)]
    # reversed poly: w^d u(1/w)/cu[0] = 1*w^d + (cu[1]/cu[0]) w^(d-1) + ... + cu[d]/cu[0]; e_k(w) = +-cu[k]/cu[0]
    nuw = min(pari(wv[k - 1]) / k for k in range(1, du + 1))
    assert nuw > 0, "a point of the divisor is not in the residue disk of infinity"
    chi = charpoly_t(D, g)
    d = int(pari.poldegree(chi, 'T'))
    # elementary symmetric functions e_k = (-1)^k coef
    e = [pari(1)] + [(-1)**k * pari.polcoef(chi, d - k, 'T') for k in range(1, d + 1)]
    # valuation check: newton polygon of chi at p -> min valuation of roots
    vals = [pari.valuation(c, p) if c != 0 else 10**9 for c in e]
    # all roots of positive valuation iff v(e_k) > 0 for all k >= 1 ... and min root valuation nu = min_k v(e_k)/k (Newton polygon)
    nu = min(pari(vals[k]) / k for k in range(1, d + 1))
    assert nu > 0, "not all points in the disk of infinity"
    M = len(expansions[0]) - 1
    # power sums mod p^(K + extra), Newton: p_m = sum_{i=1}^{m-1} (-1)^(i-1) e_i p_{m-i} + (-1)^(m-1) m e_m
    Kx = K + 10
    mod = pari(p)**Kx
    ee = [pari.Mod(c, mod) if True else c for c in e]   # e_k are p-integral rationals
    ps = [None] * (M + 1)
    for m in range(1, M + 1):
        s = pari.Mod(0, mod)
        for i in range(1, min(m - 1, d) + 1):
            s += (-1)**(i - 1) * ee[i] * ps[m - i]
        if m <= d:
            s += (-1)**(m - 1) * m * ee[m]
        ps[m] = s
    # check tail: terms m with m*nu - v_p(m) >= K can be dropped; need M large enough
    import math
    need = 0
    for m in range(1, 10 * M):
        if m * nu - math.log(m, p) < K + 1:
            need = m
    assert M >= need, f"expansion order {M} too small, need {need}"
    logv = []
    for j in range(g):
        s = pari(0)
        for m in range(1, M + 1):
            a = expansions[j][m]
            if a == 0:
                continue
            # a = (p-integral)/(m-ish); p_m known mod p^Kx: lift and multiply exactly, then reduce
            s += a * pari.lift(ps[m])
        logv.append(s)
    return logv, nu


# ------------------------------------------------------------------ general logarithm on J^1
class RingQ:
    """Z_q / p^N as (Z/p^N)[X]/(phi), phi monic integral (unramified lift); elements are pari t_POLMOD"""
    def __init__(self, phi, p, N):
        self.p, self.N = p, N
        self.mod = pari(p)**N
        self.phi = pari.Mod(1, self.mod) * phi
        self.f = int(pari.poldegree(phi))
    def el(self, a):
        """a: polynomial in x with rational p-integral coefficients"""
        a = pari(a)
        return pari.Mod(pari.Mod(1, self.mod) * a, self.phi)
    def inv(self, a):
        # Newton: z <- z (2 - a z), initial value = inverse mod p (via F_q)
        p = self.p
        abar = pari.Mod(pari.Mod(1, p) * pari.lift(pari.lift(a)), pari.Mod(1, p) * pari.lift(self.phi))
        z0 = abar**(-1)
        z = self.el(pari.lift(pari.lift(z0)))
        prec = 1
        while prec < self.N:
            z = z * (2 - a * z)
            prec *= 2
        assert pari.lift(pari.lift(a * z - 1)) == 0 or all(pari.valuation(pari.lift(c), p) >= self.N for c in pari.Vec(pari.lift(a * z - 1)))
        return z
    def sqrt(self, a, approx):
        """square root of a unit a close to approx (mod p)"""
        z = approx
        for _ in range(int(self.N).bit_length() + 3):
            z = (z + a * self.inv(z)) / 2
        return z
    def trace(self, a):
        return pari.trace(a)
    def is_zero_mod_p(self, a):
        return all(pari.lift(c) % self.p == 0 for c in pari.Vec(pari.lift(a)))
    def val_ge(self, a, v):
        return all(pari.valuation(pari.lift(c), self.p) >= v for c in pari.Vec(pari.lift(a)) if pari.lift(c) != 0)

def padic_int(c, p, N):
    """t_PADIC (or rational) -> integer mod p^N (requires valuation >= 0)"""
    c = pari(c)
    if str(pari.type(c)) in ('t_INT', 't_FRAC'):
        assert pari.valuation(pari.denominator(c), p) == 0
        return pari.lift(pari.Mod(c, pari(p)**N))
    assert pari.valuation(c, p) >= 0
    return pari.lift(pari.Mod(pari.truncate(c), pari(p)**N))

def tiny_pair(f, g, p, N, phi_a, phi_b, vpoly, M):
    """sum over the Galois orbit of int_{iota P_b}^{P_a} omega_j, j < g, where P_a = (alpha_a, Y_a) with alpha_a root of
    phi_a, P_b = (alpha_b, Y_b), alpha_b root of phi_b close to alpha_a, Y = v(alpha) (vpoly exact rational)."""
    R = RingQ(phi_a, p, N)
    aa = R.el(X)
    phb = pari.Mod(1, R.mod) * phi_b
    dphb = pari.deriv(phb)
    z = aa
    for _ in range(int(N).bit_length() + 3):
        z = z - pari.subst(pari.lift(phb), 'x', z) * R.inv(pari.subst(pari.lift(dphb), 'x', z))
    ab = z
    # Y values: Newton square roots of f(alpha) starting from v(alpha) mod p (v exact rational, reduced mod phi exactly)
    def yval(alpha_poly_el):
        fa = pari.subst(pari.lift(pari.Mod(1, R.mod) * f), 'x', alpha_poly_el)
        return fa
    fa_a = pari.subst(pari.Mod(1, R.mod) * f, 'x', aa)
    fa_b = pari.subst(pari.Mod(1, R.mod) * f, 'x', ab)
    # approximate Y via v: v(alpha) computed exactly modulo the rational phi (only mod p needed)
    def v_at(alpha_el):
        # v(alpha) mod p: reduce v's coefficients mod p is impossible if they are non-integral; use v(X) mod phi_a in Q[X]
        return None
    va_exact = pari.lift(pari.Mod(vpoly, phi_a))          # exact rational polynomial of degree < f
    # Y_a mod p
    def mod_p_el(a):
        return R.el(pari.lift(pari.Mod(a, pari(p)**3)) if False else a)
    # v(alpha_a): va_exact should be p-integral up to the truncation of phi_a
    Ya0 = R.el(pari.Pol([padic_int(c, p, N) if pari.valuation(c, p) >= 0 else 0 for c in pari.Vec(pari.Pol(va_exact))]) if va_exact != 0 else 0)
    Ya = R.sqrt(fa_a, Ya0)
    assert R.is_zero_mod_p(Ya - Ya0)
    # Y_b mod p: v(alpha_b); alpha_b = alpha_a + delta, so v(alpha_b) = v(alpha_a) + ... ; use v reduced mod phi_b mapped:
    vb_exact = pari.lift(pari.Mod(vpoly, phi_b))
    Yb0_poly = pari.Pol([padic_int(c, p, N) if pari.valuation(c, p) >= 0 else 0 for c in pari.Vec(pari.Pol(vb_exact))]) if vb_exact != 0 else pari(0)
    Yb0 = pari.subst(pari.lift(pari.Mod(1, R.mod) * Yb0_poly), 'x', ab) if Yb0_poly != 0 else R.el(0)
    Yb = R.sqrt(fa_b, Yb0)
    assert R.is_zero_mod_p(Yb - Yb0)
    # iota P_b = (ab, -Yb) must be in the disk of P_a = (aa, Ya)
    assert R.is_zero_mod_p(aa - ab) and R.is_zero_mod_p(Ya + Yb), "pair not in matching disks"
    assert not R.is_zero_mod_p(Ya), "Weierstrass disk"
    delta = aa - ab
    # series in T: Y(T) = -Yb (1 + zz(T))^(1/2), zz = (f(ab+T) - Yb^2)/Yb^2
    T = pari('varhigher("S")')                               # series variable of higher priority than x
    fT = pari.subst(pari.Mod(1, R.mod) * f, 'x', ab + T)    # polynomial in S with polmod coeffs
    iYb2 = R.inv(Yb * Yb)
    zz = (fT - Yb * Yb) * iYb2
    # (1+zz)^(-1/2) = sum binom(-1/2, n) zz^n, truncated at T^M
    def trunc(s):
        return sum(pari.polcoef(s, i, T) * T**i for i in range(M + 1))
    ser = pari(0) * T
    term = pari(1) + 0 * T
    for nn in range(M + 1):
        b = pari.binomial(pari(-1) / 2, nn)
        ser = ser + b * term
        term = trunc(term * zz)
    ser = trunc(ser)
    iYb = R.inv(Yb)
    out = []
    for j in range(g):
        integrand = trunc((ab + T)**j * ser) * (-iYb) / 2
        tot = R.el(0)
        dpow = delta
        for m in range(M + 1):
            c = pari.polcoef(integrand, m, T)
            # c * delta^(m+1) / (m+1)
            vm = int(pari.valuation(m + 1, p))
            num = c * dpow
            if vm:
                assert R.val_ge(num, vm)
                num = R.el(pari.Pol([pari.lift(cc) // pari(p)**vm for cc in pari.Vec(pari.lift(num))]) if pari.lift(num) != 0 else 0)
            tot = tot + num * R.el(pari.lift(pari.Mod(pari(m + 1) / pari(p)**vm, R.mod)**(-1)) )
            dpow = dpow * delta
        out.append(pari.trace(tot))
    return out

def log_J1_general(E, f, g, p, K, expansions, N=60):
    """log of E in J^1: points in the disk of infinity by power sums, finite points in pairs (P_a, P_b) with
    P_b-bar = iota P_a-bar by tiny integrals over unramified extensions. Returns list of g elements of Z/p^K (as rationals)."""
    u, v = E
    du = int(pari.poldegree(u))
    fac = pari.factorpadic(u, p, N)
    nf_ = int(pari.matsize(fac)[0])
    facs = [fac[0][i] for i in range(nf_)]
    assert all(int(fac[1][i]) == 1 for i in range(nf_)), "repeated p-adic factor"
    inf_f, fin_f = [], []
    for phi in facs:
        sl = pari.newtonpoly(phi, p)
        if all(s < 0 for s in sl):
            inf_f.append(phi)
        elif all(s >= 0 for s in sl):
            fin_f.append(phi)
        else:
            raise ValueError("mixed factor")
    res = [pari(0)] * g
    M = len(expansions[0]) - 1
    info = {'inf_deg': sum(int(pari.poldegree(q)) for q in inf_f), 'pairs': []}
    if inf_f:
        # reversed product polynomial in w with p-integral coefficients, truncated
        uinf = pari(1)
        for q in inf_f:
            uinf = uinf * q
        dinf = int(pari.poldegree(uinf))
        rev = pari.polrecip(uinf)
        rev = rev / pari.pollead(rev)
        w = pari('w')
        revQ = sum(pari(padic_int(pari.polcoef(rev, i), p, N)) * w**i for i in range(dinf + 1))
        # exactly monic
        revQ = revQ - pari.polcoef(revQ, dinf, 'w') * w**dinf + w**dinf
        Vw = pari.substpol(pari.subst(v, 'x', 1 / w) * w**g, 'w', w)
        Vw = pari.simplify(Vw)
        T = pari('T')
        num = pari.polresultant(revQ, T * Vw - 1, 'w')
        den = pari.polresultant(revQ, Vw, 'w')
        chi = num / den
        chi = chi / pari.pollead(chi)
        d = int(pari.poldegree(chi, 'T'))
        e = [pari(1)] + [(-1)**kk * pari.polcoef(chi, d - kk, 'T') for kk in range(1, d + 1)]
        vals = [pari.valuation(c, p) if c != 0 else 10**9 for c in e]
        nu = min(pari(vals[kk]) / kk for kk in range(1, d + 1))
        assert nu > 0
        import math
        for m in range(M + 1, 20 * M):
            assert m * nu - math.log(m, p) >= K + 1, "expansion too short"
        Kx = K + 10
        mod = pari(p)**Kx
        ee = [pari.Mod(c, mod) for c in e]
        ps = [None] * (M + 1)
        for m in range(1, M + 1):
            s = pari.Mod(0, mod)
            for i in range(1, min(m - 1, d) + 1):
                s += (-1)**(i - 1) * ee[i] * ps[m - i]
            if m <= d:
                s += (-1)**(m - 1) * m * ee[m]
            ps[m] = s
        for j in range(g):
            s = pari(0)
            for m in range(1, M + 1):
                a = expansions[j][m]
                if a != 0:
                    s += a * pari.lift(ps[m])
            res[j] += s
        info['nu_inf'] = nu
    # finite pairs
    used = set()
    for i, pa in enumerate(fin_f):
        if i in used:
            continue
        pab = pari.Mod(1, p) * pari.Pol([padic_int(c, p, N) for c in pari.Vec(pa)])
        partner = None
        for j2, pb in enumerate(fin_f):
            if j2 == i or j2 in used:
                continue
            pbb = pari.Mod(1, p) * pari.Pol([padic_int(c, p, N) for c in pari.Vec(pb)])
            if pab == pbb:
                partner = j2
                break
        if partner is None:
            # conjugate pair inside one quadratic factor (reduction a square, f(xbar) a non-square)?
            rf = pari.factor(pab)
            if int(pari.poldegree(pa)) == 2 and int(pari.matsize(rf)[0]) == 1 and int(rf[1][0]) == 2:
                xb = -pari.polcoef(rf[0][0], 0)
                if not pari.issquare(pari.subst(pari.Mod(1, p) * f, 'x', xb)):
                    used.add(i)
                    phi_c = pari.Pol([padic_int(c, p, N) for c in pari.Vec(pa)])
                    tp = tiny_conj_pair(f, g, p, N, phi_c, v, M)
                    for j in range(g):
                        res[j] += to_rat(tp[j])
                    info['pairs'].append('conj2')
                    continue
            raise ValueError("unpaired finite factor (non-generic reduction)")
        if int(pari.poldegree(pari.gcd(pab, pari.Mod(1, p) * f))) > 0:
            raise ValueError("pair in a Weierstrass disk")
        if not pari.polisirreducible(pab):
            raise ValueError("ramified/non-irreducible residue factor")
        used.add(i); used.add(partner)
        phi_a = pari.Pol([padic_int(c, p, N) for c in pari.Vec(pa)])
        phi_b = pari.Pol([padic_int(c, p, N) for c in pari.Vec(fin_f[partner])])
        # decide which of the two is "a": the Y-reductions must be opposite; tiny_pair checks it
        tp = tiny_pair(f, g, p, N, phi_a, phi_b, v, M)
        for j in range(g):
            res[j] += to_rat(tp[j])
        info['pairs'].append(int(pari.poldegree(phi_a)))
    # reduce mod p^K
    out = []
    for c in res:
        out.append(to_rat(c))
    return out, info

def to_rat(c):
    c = pari(c)
    for _ in range(6):
        t = str(pari.type(c))
        if t in ('t_INTMOD', 't_POLMOD'):
            c = pari.lift(c)
        elif t == 't_POL':
            assert pari.poldegree(c) <= 0
            c = pari.polcoef(c, 0)
        else:
            break
    assert str(pari.type(c)) in ('t_INT', 't_FRAC'), pari.type(c)
    return c


def tiny_conj_pair(f, g, p, N, phi, vpoly, M):
    """phi: Q_p-irreducible quadratic factor of u (integer approximation mod p^N) with reduction (x - xbar)^2 and
    f(xbar) a non-square mod p: its two roots alpha, sigma(alpha) lie in the unramified quadratic extension L and
    the points P_a = (alpha, v(alpha)), P_b = sigma(P_a) satisfy P_b-bar = iota P_a-bar. Returns the g values
    int_{iota P_b}^{P_a} omega_j (in Q_p, as integers mod p^(N-10))."""
    mod = pari(p)**N
    phi = pari(phi)
    c1, c0 = pari.polcoef(phi, 1), pari.polcoef(phi, 0)
    # best integer approximation x0 of the double root, and e with phi(x0 + p^e t)/p^(2e) irreducible mod p
    x0 = pari.lift(pari.Mod(-c1, p) / 2)
    while True:
        a = 2 * x0 + c1
        b = x0 * x0 + c1 * x0 + c0
        vb = int(pari.valuation(b, p))
        e = vb // 2
        assert vb >= 2 and int(pari.valuation(a, p)) >= e, (vb, pari.valuation(a, p))
        a1 = a / pari(p)**e
        b1 = b / pari(p)**(2 * e)
        red = pari.Mod(1, p) * (pari('t')**2 + a1 * pari('t') + b1)
        if pari.polisirreducible(red):
            break
        # red = (t - r)^2 mod p (it must be a square if it is reducible with phi irreducible): shift x0
        r = pari.lift(pari.Mod(-a1, p) / 2)
        x0 = x0 + r * pari(p)**e
    # arithmetic in O_L = Z_p[eps], eps^2 = -a1 eps - b1 (exact integer pairs mod p^N)
    a1m, b1m = pari.Mod(a1, mod), pari.Mod(b1, mod)
    def mul(u, w):
        A1, B1 = u; A2, B2 = w
        return (A1 * A2 - b1m * B1 * B2, A1 * B2 + A2 * B1 - a1m * B1 * B2)
    def add(u, w):
        return (u[0] + w[0], u[1] + w[1])
    def scal(c, u):
        return (c * u[0], c * u[1])
    def conj(u):  # sigma(eps) = -a1 - eps
        return (u[0] - a1m * u[1], -u[1])
    def norm(u):
        w = mul(u, conj(u))
        return w[0]
    def inv(u):
        return scal(1 / norm(u), conj(u))
    one = (pari.Mod(1, mod), pari.Mod(0, mod))
    epsv = (pari.Mod(0, mod), pari.Mod(1, mod))
    pe = pari(p)**e
    delta = scal(pari.Mod(pe, mod), epsv)
    # v(alpha) = v(x0 + delta): exact rational pairs, then reduce
    vco = [pari.polcoef(vpoly, k) for k in range(int(pari.poldegree(vpoly)) + 1)]
    # exact: (x0 + pe*eps)^k in rational pairs with eps^2 = -a1 eps - b1
    def mulQ(u, w):
        A1, B1 = u; A2, B2 = w
        return (A1 * A2 - b1 * B1 * B2, A1 * B2 + A2 * B1 - a1 * B1 * B2)
    powk = (pari(1), pari(0))
    base = (x0, pe)
    vA = (pari(0), pari(0))
    for k_, ck in enumerate(vco):
        if k_ > 0:
            powk = mulQ(powk, base)
        vA = (vA[0] + ck * powk[0], vA[1] + ck * powk[1])
    assert pari.valuation(vA[0], p) >= 0 and pari.valuation(vA[1], p) >= 0, "v(alpha) not integral in the basis {1, eps}"
    vAm = (pari.Mod(vA[0], mod), pari.Mod(vA[1], mod))
    assert pari.lift(norm(vAm)) % p != 0, "Weierstrass"
    # z(delta) = (f(x0 + delta) - f(x0))/f(x0)
    fx0 = pari.subst(f, 'x', x0)
    assert fx0 % p != 0
    fco = [pari.polcoef(f, k) for k in range(int(pari.poldegree(f)) + 1)]
    # Taylor coefficients of f at x0: f(x0 + T) = sum t_i T^i
    T = pari('varhigher("S")')
    fT = pari.subst(f, 'x', x0 + T)
    tc = [pari.polcoef(fT, i, T) for i in range(int(pari.poldegree(f)) + 1)]
    zpoly_coeffs = [pari(0)] + [tc[i] / fx0 for i in range(1, len(tc))]   # z(T) = sum_{i>=1} (t_i/f(x0)) T^i
    # z(delta) in O_L
    dpow = one
    zd = (pari.Mod(0, mod), pari.Mod(0, mod))
    for i in range(1, len(zpoly_coeffs)):
        dpow = mul(dpow, delta)
        zd = add(zd, scal(pari.Mod(zpoly_coeffs[i], mod), dpow))
    # (1+zd)^(1/2)
    sq = one
    term = one
    for n in range(1, 4 * N):
        term = mul(term, zd)
        sq = add(sq, scal(pari.Mod(pari.binomial(pari(1) / 2, n), mod), term))
    rho = mul(mul(add(scal(pari.Mod(2, mod), epsv), (a1m, pari.Mod(0, mod))), sq), inv(vAm))
    # rho must lie in Z_p: eps-coordinate ~ 0
    assert pari.valuation(pari.lift(rho[1]), p) >= N - 12 if pari.lift(rho[1]) != 0 else True, "rho not in Q_p"
    rhoQ = pari.lift(rho[0])
    # series r_m: t^j / (2 (1 + z(T))^(1/2)) = sum r_m T^m  (rational), j < g
    zT = sum(zpoly_coeffs[i] * T**i for i in range(1, len(zpoly_coeffs)))
    def trunc(s):
        return sum(pari.polcoef(s, i, T) * T**i for i in range(M + 1))
    ser = pari(0)
    term = pari(1)
    for n in range(M + 1):
        ser = ser + pari.binomial(pari(-1) / 2, n) * term
        term = trunc(term * zT)
    ser = trunc(ser)
    # eps^n coordinates B'_n
    Bs = [None] * (M + 2)
    epow = one
    for n in range(1, M + 2):
        epow = mul(epow, epsv)
        Bs[n] = epow[1]
    out = []
    for j in range(g):
        integrand = trunc((x0 + T)**j * ser) / 2
        S = pari(0)
        for m in range(M + 1):
            r = pari.polcoef(integrand, m, T)
            if r == 0:
                continue
            # r * p^(e(m+1)) * B'_{m+1} / (m+1)
            S += r * pari(p)**(e * (m + 1)) * pari.lift(Bs[m + 1]) / (m + 1)
        out.append(rhoQ * S)
    return out
