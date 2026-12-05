"""Written by an AI model (g2), not read by a person.
EXACT treatment of case (deg tau_a, deg tau_b) = (2, 2) for two parallel totally even rows at d = 8.
Both h constant: tau_a^* D4 = tau_b^* D4 =: E as divisors (PL).  sigma_a, sigma_b = deck involutions; sigma_a = sigma_b
is the composite case.  Otherwise: G = <sigma_a, sigma_b> acts on the finite set supp E (>= 4 points), so G is a
finite dihedral group D_n, n >= 2; a double point of E is a ramification point of tau_a and of tau_b over D4, i.e. a
common fixed point of sigma_a and sigma_b -- impossible in a finite dihedral group; hence E is reduced, contains no
fixed point of sigma_a or sigma_b, and is a union of G-orbits: orbit sizes 2n (generic), n (endpoints of one class of
half-turn axes; for n = 2 the three axes), 2 (the poles).  Since sigma_a and sigma_b lie in different classes when
n is even (they generate D_n), every size-n orbit contains fixed points of sigma_a or sigma_b, except for n = 2 the
orbit of the third axis.  |E| = 8 leaves: n = 4 (one generic orbit), n = 3 (one generic orbit + the poles), n = 2
(two generic orbits, or one generic orbit + the third-axis orbit + ... = 6: impossible).
Model: sigma_a(z) = 1/z, sigma_b(z) = zeta/z (zeta a primitive n-th root of 1), tau_a = (z^2 + 1 : z),
tau_b = (z^2 + zeta : z) up to Moebius maps mu_a, mu_b onto the target, which must send tau_a(E), tau_b(E) (harmonic
quadruples) onto D4 = {0, oo, 1, -1}: 8 choices each.  Conditions: tau_a(E), tau_b(E) harmonic.  For each solution,
each (mu_a, mu_b) and each assignment of the rows, the curve's (b, r, g) is computed exactly (factorisation over a
number field).  usage: par22_exact.py"""
import itertools, sys, time
from sage.all__sagemath_singular import (QQ, PolynomialRing, CyclotomicField, NumberField, matrix, GF, QQbar)

def harmonic_poly(ys):
    # ys: list of 4 points as pairs (num, den); returns product over the 3 pairings of the harmonic condition
    def d(p, q): return p[0] * q[1] - p[1] * q[0]
    y1, y2, y3, y4 = ys
    out = 1
    for (a, b), (c, e) in (((y1, y2), (y3, y4)), ((y1, y3), (y2, y4)), ((y1, y4), (y2, y3))):
        out *= d(a, c) * d(b, e) + d(a, e) * d(b, c)
    return out
sols = []
for n in (2, 3, 4):
    K = CyclotomicField(2 * n if n > 2 else 4); zeta = K.gen() ** (2 if n > 2 else 2)   # primitive n-th root
    if n == 2: zeta = K(-1)
    assert zeta ** n == 1 and all(zeta ** k != 1 for k in range(1, n))
    nv = 2 if n == 2 else 1
    R = PolynomialRing(K, ['w%d' % i for i in range(nv)]); W = R.gens()
    def orbit(w):  # generic D_n orbit of w, grouped into sigma_a-orbits {x, 1/x}: x = zeta^k w, 1/x = zeta^-k / w
        return [(zeta ** k * w, 1) for k in range(n)], [(1, zeta ** k * w) for k in range(n)]
    # sigma_a-orbit representatives and tau_a values: tau_a(x) = (x^2 + 1 : x)
    def ta(p): return (p[0] ** 2 + p[1] ** 2, p[0] * p[1])
    def tb(p): return (p[0] ** 2 + zeta * p[1] ** 2, p[0] * p[1])
    pts = []
    for w in W:
        A, B = orbit(w); pts += A + B
    if n == 3: pts += [(0, 1), (1, 0)]
    # sigma_a-orbits: x and 1/x; sigma_b-orbits: x and zeta/x
    def sig_orbits(sig):
        rem = list(range(len(pts))); out = []
        while rem:
            i = rem.pop(0); p = pts[i]; q = sig(p)
            j = next(j for j in rem if pts[j][0] * q[1] - pts[j][1] * q[0] == 0)
            rem.remove(j); out.append(i)
        return out
    # use generic numeric w to find the orbit pairing (symbolic equality of projective points)
    ia = sig_orbits(lambda p: (p[1], p[0])); ib = sig_orbits(lambda p: (zeta * p[1], p[0]))
    Ha = harmonic_poly([ta(pts[i]) for i in ia]); Hb = harmonic_poly([tb(pts[i]) for i in ib])
    # non-degeneracy: the 8 points distinct and not fixed points of sigma_a, sigma_b (w != 0, w^2 != 1, w^2 != zeta, ...)
    I = R.ideal([R(Ha), R(Hb)])
    if nv == 1:
        g = I.gens()[0].gcd(I.gens()[1]) if len(I.gens()) == 2 else I.gens()[0]
        Rw = PolynomialRing(K, 'x'); g1 = Rw(g.subs({W[0]: Rw.gen()})) if g != 0 else None
        print('n = %d: gcd of the two harmonic conditions has degree %s' % (n, None if g1 is None else g1.degree()))
        if g1 is not None and g1.degree() > 0:
            for fac, e in g1.factor(): sols.append((n, K, zeta, fac, None))
    else:
        dim = I.dimension(); print('n = 2: harmonic ideal dimension', dim)
        if dim == 0:
            for P_ in I.minimal_associated_primes(): sols.append((n, K, zeta, None, P_))
        else: sols.append((n, K, zeta, 'posdim', I))

print('solution components:', len(sols))
# negative control: w = 2 (n = 3) is not a solution, and the PL identity fails for the resulting tau's
K3 = CyclotomicField(6); z3 = K3.gen() ** 2
Rc = PolynomialRing(K3, 'tt,ss'); tt, ss = Rc.gens()
Eb = [(z3 ** k * 2, 1) for k in range(3)] + [(1, z3 ** k * 2) for k in range(3)] + [(0, 1), (1, 0)]
qa = sorted(set(str((p[0] ** 2 + p[1] ** 2) / (p[0] * p[1])) if p[0] * p[1] != 0 else 'inf' for p in Eb))
print('negative control (n = 3, w = 2): tau_a(E) has', len(qa), 'points; harmonic:',
      harmonic_poly([((p[0] ** 2 + p[1] ** 2), p[0] * p[1]) for p in [Eb[0], Eb[1], Eb[2], Eb[6]]]) == 0)
for s_ in sols: print('  n = %d:' % s_[0], s_[3] if s_[3] is not None else s_[4].gens())
sys.stdout.flush()

# ---------------- stage 2: exact genus for every component -------------------------------------------------------
def ext(F, f):
    """f irreducible univariate over the absolute field F: return (A, root, emb F -> A)."""
    if f.degree() == 1: return F, -f[0] / f[1], (lambda x: x)
    F2 = F.extension(f, 'c'); A0 = F2.absolute_field('a'); fromA0, toA0 = A0.structure()
    A, fromA, toA = A0.optimized_representation()
    return A, toA(toA0(F2.gen())), (lambda x, F2=F2, toA0=toA0, toA=toA: toA(toA0(F2(x))))
def min_factor(g):
    fs = [f for f, e in g.factor()]; return min(fs, key=lambda f: f.degree())
def mob_from3(F, src, dst):
    def std(p1, p2, p3):
        A_ = matrix(F, [[p1[0], p2[0]], [p1[1], p2[1]]])
        lam = A_.solve_right(matrix(F, [[p3[0]], [p3[1]]]))
        return matrix(F, [[p1[0] * lam[0, 0], p2[0] * lam[1, 0]], [p1[1] * lam[0, 0], p2[1] * lam[1, 0]]])
    return std(*dst) * std(*src).inverse()
def peq(p, q): return p[0] * q[1] - p[1] * q[0] == 0
D4pts = [(0, 1), (1, 0), (1, 1), (-1, 1)]
def to_D4(F, Q):
    """all Moebius maps (2x2 over F) sending the 4 points Q onto D4"""
    out = []
    for perm in itertools.permutations(range(4)):
        dst = [tuple(F(x) for x in D4pts[perm[i]]) for i in range(4)]
        try: M = mob_from3(F, Q[:3], dst[:3])
        except Exception: continue
        if M.det() == 0: continue
        img = M * matrix(F, [[Q[3][0]], [Q[3][1]]])
        if peq((img[0, 0], img[1, 0]), dst[3]): out.append(M)
    return out
def XYZ(u, v): return (u ** 2 - 2 * u * v - v ** 2, u ** 2 + 2 * u * v - v ** 2, u ** 2 + v ** 2)
def D4f(u, v): return u * v * (u ** 2 - v ** 2)
def genus_data(A, forms, cache):
    Rt = PolynomialRing(A, 'T'); T = Rt.gen(); us = []; labels = {}
    for f in forms:
        if f == 0: return 'zero form'
        g = f.subs({f.parent().gen(1): 1}); g = Rt(g.univariate_polynomial() if hasattr(g, 'univariate_polynomial') else g)
        key = (str(g.monic()), 8 - g.degree())
        if key not in cache:
            u = set(); lab = {}
            if (8 - g.degree()) % 2: u.add('inf'); lab['inf'] = 1
            for fac, e in g.factor():
                if e % 2: u.add(str(fac)); lab[str(fac)] = fac.degree()
            cache[key] = (frozenset(u), lab)
        u, lab = cache[key]; us.append(u); labels.update(lab)
    b = sum(labels.values()); labs = sorted(labels)
    Mx = [[1 if l in u else 0 for l in labs] for u in us]
    rows = [[(x - y) % 2 for x, y in zip(rw, Mx[0])] for rw in Mx[1:]]
    r = matrix(GF(2), rows).rank() if labs else 0
    return (b, r, 1 + 2 ** r * (b - 4) / 4)
def birational(A, phi, t, s):
    """True if phi (base points removed) has a fibre of exactly one point at one of several test values; else the
    certificate of compositeness is checked separately (involution rho: t -> -t)."""
    Rt = PolynomialRing(A, 'T'); T = Rt.gen()
    fz = [Rt(f.subs({t: T, s: 1})) for f in phi]
    b = fz[0].gcd(fz[1]).gcd(fz[2]); fz = [f // b for f in fz]
    degs = []
    for z0 in (2, 3, 5, 7, 11):
        v0 = [f(z0) for f in fz]
        if all(x == 0 for x in v0): continue
        g = Rt(0)
        for i in range(3):
            for j in range(i + 1, 3): g = g.gcd(fz[i] * v0[j] - fz[j] * v0[i])
        degs.append(g.degree())
        if g.degree() == 1: return True
    return False
def rho_invariant(phi, t, s):
    """certificate: phi(-t, s) is proportional to phi(t, s) (then phi factors through t -> t^2: composite)"""
    q = [f.subs({t: -t}) for f in phi]
    i0 = next(i for i in range(3) if phi[i] != 0); m = phi[i0].monomials()[0]
    lam = q[i0].monomial_coefficient(m) / phi[i0].monomial_coefficient(m)
    return all(q[i] == lam * phi[i] for i in range(3))
GLOBAL = {}
for (n, K, zeta, fac, P_) in sols:
    t0 = time.time()
    # --- a point of the component over a number field A
    if P_ is None:
        if fac.degree() == 1 and fac[0] == 0: print('n=%d %s: w = 0 (degenerate), skipped' % (n, fac)); continue
        A, wv, emb = ext(K, fac); ws = [wv]
    elif isinstance(fac, str):
        print('positive-dimensional component: NOT HANDLED'); continue
    else:
        Rk = P_.ring(); W0, W1 = Rk.gens()
        if P_ == Rk.ideal([W0, W1]): print('n=2 (w0, w1) = (0, 0): degenerate, skipped'); continue
        g1 = P_.elimination_ideal([W0]).gens()[0]
        Ru = PolynomialRing(K, 'x'); x = Ru.gen()
        g1u = Ru(g1.subs({W1: x, W0: 0}))
        A1, w1v, e1 = ext(K, min_factor(g1u))
        RA = PolynomialRing(A1, 'x'); xa = RA.gen()
        gg = RA(0)
        for gen in P_.gens():
            gg = gg.gcd(sum(e1(c) * xa ** m[0] * w1v ** m[1] for c, m in zip(gen.coefficients(), gen.exponents())))
        A, w0v, e2 = ext(A1, min_factor(gg))
        emb = lambda c, e1=e1, e2=e2: e2(e1(c)); ws = [w0v, e2(w1v)]
        assert all(P_gen.subs({W0: 0, W1: 0}) is not None for P_gen in P_.gens())
        for gen in P_.gens():
            assert sum(emb(c) * ws[0] ** m[0] * ws[1] ** m[1] for c, m in zip(gen.coefficients(), gen.exponents())) == 0
    z = emb(zeta)
    # --- E: the D_n-orbits; sigma_a = 1/x, sigma_b = zeta/x; check reducedness and avoidance of fixed points
    pts = []
    for w in ws: pts += [(z ** k * w, A(1)) for k in range(n)] + [(A(1), z ** k * w) for k in range(n)]
    if n == 3: pts += [(A(0), A(1)), (A(1), A(0))]
    distinct = all(not peq(pts[i], pts[j]) for i in range(8) for j in range(i + 1, 8))
    fixa = any(peq(p, (p[1], p[0])) for p in pts); fixb = any(peq(p, (z * p[1], p[0])) for p in pts)
    if not distinct or fixa or fixb:
        print('n=%d component %s: degenerate (distinct %s, fixed by sigma_a %s / sigma_b %s), skipped' % (n, ws, distinct, fixa, fixb)); continue
    def img(p, c): return (p[0] ** 2 + c * p[1] ** 2, p[0] * p[1])
    def four(c):
        out = []
        for p in pts:
            q = img(p, c)
            if not any(peq(q, o) for o in out): out.append(q)
        return out
    Qa, Qb = four(A(1)), four(z)
    assert len(Qa) == 4 and len(Qb) == 4, (len(Qa), len(Qb))
    Mas, Mbs = to_D4(A, Qa), to_D4(A, Qb)
    R2 = PolynomialRing(A, 't,s'); t, s = R2.gens()
    ta0, tb0 = (t ** 2 + s ** 2, t * s), (t ** 2 + z * s ** 2, t * s)
    res = {}; cache = {}; nbir = {True: 0, False: 0, None: 0}
    for Ma in Mas:
        ta = (Ma[0, 0] * ta0[0] + Ma[0, 1] * ta0[1], Ma[1, 0] * ta0[0] + Ma[1, 1] * ta0[1])
        for Mb in Mbs:
            tb = (Mb[0, 0] * tb0[0] + Mb[0, 1] * tb0[1], Mb[1, 0] * tb0[0] + Mb[1, 1] * tb0[1])
            L, Rr = D4f(*ta), D4f(*tb)
            mono = L.monomials()[0]; c = L.monomial_coefficient(mono) / Rr.monomial_coefficient(mono)
            assert L == c * Rr, 'PL identity fails'          # positive check of the derivation
            rowA = [q ** 2 for q in XYZ(*ta)]; rowA = [rowA[0], rowA[2], rowA[1]]
            rowB = [c * q ** 2 for q in XYZ(*tb)]; rowB = [rowB[0], rowB[2], rowB[1]]
            for ia, ib in ((-1, 0), (0, -1), (-1, 1), (1, -1), (0, 1), (1, 0)):
                rows = {ia: rowA, ib: rowB}; ic = ({-1, 0, 1} - {ia, ib}).pop()
                if ic == 1: rows[1] = [2 * rows[0][j] - rows[-1][j] for j in range(3)]
                elif ic == -1: rows[-1] = [2 * rows[0][j] - rows[1][j] for j in range(3)]
                else: rows[0] = [(rows[-1][j] + rows[1][j]) / 2 for j in range(3)]
                forms = [rows[i][j] for i in (-1, 0, 1) for j in range(3)]
                # f = (E, alpha, beta): E = l_00, alpha = (l_{1,0} - l_{-1,0})/2, beta = (l_{0,1} - l_{0,-1})/2
                phi = (rows[0][1], rows[1][1] - rows[-1][1], rows[0][2] - rows[0][0])
                bi = birational(A, phi, t, s); nbir[bi] += 1
                if bi: gd = genus_data(A, forms, cache); key = (gd, 'birational')
                else: key = ('composite, rho-certificate' if rho_invariant(phi, t, s) else 'NOT birational, NO certificate',)
                res[key] = res.get(key, 0) + 1
                GLOBAL[key] = GLOBAL.get(key, 0) + 1
    print('n=%d, field degree %d, w = %s: %d x %d Moebius choices; (b, r, g) -> count: %s (%.0f s)'
          % (n, A.absolute_degree(), ws, len(Mas), len(Mbs), res, time.time() - t0)); sys.stdout.flush()
print('RESULT (exact): (b, r, genus, map) over all components, Moebius choices and row assignments:', GLOBAL)
