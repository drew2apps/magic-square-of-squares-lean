"""Written by an AI model (g2), not read by a person.
Explicit search for case (deg tau_a, deg tau_b) = (2, 1) of two parallel totally even rows at d = 8 (Lemma PL
analysis): tau_a = mu_a(t^2) (ramified at 0, oo), h_b = t s, tau_b Moebius with tau_b^{-1}(D4) = {1, -1, i, -i}.
Enumerate: mu_a sends 0, oo to two points of D4 and 1, -1 (= t^2 at t = +-1, +-i) to the other two; tau_b any
Moebius map sending {1, -1, i, -i} onto D4.  Check D4(tau_a) = c (t s)^2 D4(tau_b) identically."""
import itertools
from sage.all__sagemath_singular import QQ, PolynomialRing, QuadraticField, matrix, CyclotomicField
K = CyclotomicField(8); z8 = K.gen(); I = z8 ** 2
R = PolynomialRing(K, 't,s'); t, s = R.gens()
D4pts = [(0, 1), (1, 0), (1, 1), (-1, 1)]        # 0, oo, 1, -1 as (num : den)
def mob_from3(src, dst):
    # Moebius matrix M with M src_i ~ dst_i (projective points)
    def std(p1, p2, p3):   # matrix sending (1:0)->p1? use standard: map 0->p1, oo->p2, 1->p3
        A = matrix(K, [[p1[0], p2[0]], [p1[1], p2[1]]])
        lam = A.solve_right(matrix(K, [[p3[0]], [p3[1]]]))
        return matrix(K, [[p1[0] * lam[0, 0], p2[0] * lam[1, 0]], [p1[1] * lam[0, 0], p2[1] * lam[1, 0]]])
    S = std(*src); D = std(*dst)
    return D * S.inverse()
def apply(M, form):  # form = (u, v) binary forms; returns M*(u, v)
    return (M[0, 0] * form[0] + M[0, 1] * form[1], M[1, 0] * form[0] + M[1, 1] * form[1])
def D4f(u, v): return u * v * (u ** 2 - v ** 2)
hits = 0
srcb = [(1, 1), (-1, 1), (I, 1), (-I, 1)]
for perm in itertools.permutations(range(4)):
    # tau_a: 0 -> D4[perm0], oo -> D4[perm1], t^2 = 1 -> D4[perm2], t^2 = -1 -> D4[perm3]
    Ma = mob_from3([(0, 1), (1, 0), (1, 1)], [D4pts[perm[0]], D4pts[perm[1]], D4pts[perm[2]]])
    m = Ma * matrix(K, [[-1], [1]])
    if m[0, 0] * D4pts[perm[3]][1] - m[1, 0] * D4pts[perm[3]][0] != 0: continue
    tau_a = apply(Ma, (t ** 2, s ** 2))
    for permb in itertools.permutations(range(4)):
        try: Mb = mob_from3(srcb[:3], [D4pts[permb[0]], D4pts[permb[1]], D4pts[permb[2]]])
        except Exception: continue
        m = Mb * matrix(K, [[srcb[3][0]], [srcb[3][1]]])
        if m[0, 0] * D4pts[permb[3]][1] - m[1, 0] * D4pts[permb[3]][0] != 0: continue
        tau_b = apply(Mb, (t, s))
        L = D4f(*tau_a); Rr = (t * s) ** 2 * D4f(*tau_b)
        c = L.coefficients()[0] / Rr.monomial_coefficient(L.monomials()[0]) if Rr.monomial_coefficient(L.monomials()[0]) != 0 else None
        if c is not None and L - c * Rr == 0:
            hits += 1
            if hits <= 4: print('hit: perm_a', perm, 'perm_b', permb, 'c =', c)
print('total (perm_a, perm_b) solutions of the PL identity:', hits)

# --- genus of the curves: for each solution and each assignment of (a, b) to two parallel rows, the third row's
# forms follow from the column relations; odd sets from the factorisation over Q(zeta8) (exact), then (b, r, genus).
from sage.all__sagemath_singular import QQbar
def XYZ(u, v): return (u ** 2 - 2 * u * v - v ** 2, u ** 2 + 2 * u * v - v ** 2, u ** 2 + v ** 2)
Rt = PolynomialRing(K, 'T'); T = Rt.gen()
def odd_set(f):
    # f homogeneous in t, s of degree 8; odd-multiplicity roots (as minimal polynomials over K + 'inf')
    out = set()
    deg_t = f.degree(t)
    if (8 - deg_t) % 2 == 1: out.add('inf')
    g = Rt(f.subs({t: T, s: 1}))
    for fac, e in g.factor():
        if e % 2 == 1: out.add(str(fac))
    return frozenset(out)
def rank_aff(vecs):
    labels = sorted(set().union(*vecs)); M = [[1 if l in v else 0 for l in labels] for v in vecs]
    from sage.all__sagemath_singular import GF
    rows = [[(a - b) % 2 for a, b in zip(r, M[0])] for r in M[1:]]
    return matrix(GF(2), rows).rank() if rows and labels else 0
def nroots(lbl):
    if lbl == 'inf': return 1
    return Rt(eval(lbl.replace('^', '**').replace('zeta8', 'z8'), {'T': T, 'z8': z8})).degree()
results = {}
sols = []
for perm in itertools.permutations(range(4)):
    Ma = mob_from3([(0, 1), (1, 0), (1, 1)], [D4pts[perm[0]], D4pts[perm[1]], D4pts[perm[2]]])
    m = Ma * matrix(K, [[-1], [1]])
    if m[0, 0] * D4pts[perm[3]][1] - m[1, 0] * D4pts[perm[3]][0] != 0: continue
    tau_a = apply(Ma, (t ** 2, s ** 2))
    for permb in itertools.permutations(range(4)):
        try: Mb = mob_from3(srcb[:3], [D4pts[permb[0]], D4pts[permb[1]], D4pts[permb[2]]])
        except Exception: continue
        m = Mb * matrix(K, [[srcb[3][0]], [srcb[3][1]]])
        if m[0, 0] * D4pts[permb[3]][1] - m[1, 0] * D4pts[permb[3]][0] != 0: continue
        tau_b = apply(Mb, (t, s))
        L = D4f(*tau_a); Rr = (t * s) ** 2 * D4f(*tau_b)
        c = L.monomial_coefficient(L.monomials()[0]) / Rr.monomial_coefficient(L.monomials()[0])
        if L - c * Rr != 0: continue
        sols.append((tau_a, tau_b, c))
print('solutions:', len(sols))
genera = {}
for tau_a, tau_b, c in sols:
    rowA = [q ** 2 for q in XYZ(*tau_a)]                     # (X, Y, Z)
    rowA = [rowA[0], rowA[2], rowA[1]]                       # columns -1, 0, 1 -> X, Z, Y
    rowB = [c * (t * s) ** 2 * q ** 2 for q in XYZ(*tau_b)]; rowB = [rowB[0], rowB[2], rowB[1]]
    for (ia, ib) in ((-1, 0), (0, -1), (-1, 1), (1, -1), (0, 1), (1, 0)):
        rows = {ia: rowA, ib: rowB}
        ic = ({-1, 0, 1} - {ia, ib}).pop()
        # column relation: l_{-1,j} + l_{1,j} = 2 l_{0,j}
        if ic == 1: rows[1] = [2 * rows[0][j] - rows[-1][j] for j in range(3)]
        elif ic == -1: rows[-1] = [2 * rows[0][j] - rows[1][j] for j in range(3)]
        else: rows[0] = [(rows[-1][j] + rows[1][j]) / 2 for j in range(3)]
        forms = [rows[i][j] for i in (-1, 0, 1) for j in range(3)]
        if any(f == 0 for f in forms): genera['degenerate'] = genera.get('degenerate', 0) + 1; continue
        # birationality (fibre test after removing base points); f = (E, alpha, beta) up to scaling
        phi = (rows[0][1], rows[1][1] - rows[-1][1], rows[0][2] - rows[0][0])
        fz = [Rt(f.subs({t: T, s: 1})) for f in phi]; b0 = fz[0].gcd(fz[1]).gcd(fz[2]); fz = [f // b0 for f in fz]
        bir = False
        for z0 in (2, 3, 5, 7, 11, 13):
            v0 = [f(z0) for f in fz]
            if all(x == 0 for x in v0): continue
            gg = Rt(0)
            for i in range(3):
                for j in range(i + 1, 3): gg = gg.gcd(fz[i] * v0[j] - fz[j] * v0[i])
            if gg.degree() == 1: bir = True; break
        if not bir:
            q = [f.subs({t: -t}) for f in phi]
            i0 = next(i for i in range(3) if phi[i] != 0); mo = phi[i0].monomials()[0]
            lam_ = q[i0].monomial_coefficient(mo) / phi[i0].monomial_coefficient(mo)
            cert = all(q[i] == lam_ * phi[i] for i in range(3))
            key = 'composite, certificate f(-t,s) ~ f(t,s)' if cert else 'NOT birational, no certificate'
            genera[key] = genera.get(key, 0) + 1
            continue
        genera['birational'] = genera.get('birational', 0) + 1
        us = [odd_set(f) for f in forms]
        labels = set().union(*us); b = sum(nroots(l) for l in labels); r = rank_aff(us)
        g = 1 + 2 ** r * (b - 4) / 4
        genera[(b, r, g)] = genera.get((b, r, g), 0) + 1
print('(b, r, genus) over all solutions and row assignments:', genera)
