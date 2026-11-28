"""Written by an AI model (z24), not read by a person.

Independent recomputation (from the prose, not from the bundle's code) of the branch configuration of X5 / X_exc /
X_max on P^1 x P^1 and of their invariants.

Exact part (sympy, Gaussian rationals): for every pair of the twelve curves, the intersection is computed by a
resultant; distinctness by a discriminant; common points of three curves by gcds. Points are then located
numerically (mpmath, 60 digits) only to attach labels; every count used is certified by the exact part.
"""
import itertools
import collections
import sympy as sp
import mpmath as mp

mp.mp.dps = 60
m, n, u, v = sp.symbols('m n u v')
I = sp.I

# the twelve forms; bidegree (deg in m,n ; deg in u,v)
FORMS = {
    '0+': m*v + I*n*u, '0-': m*v - I*n*u,
    '8+': n*v + I*m*u, '8-': n*v - I*m*u,
    'L+': (m+n)*(u-v) + I*(m-n)*(u+v), 'L-': (m+n)*(u-v) - I*(m-n)*(u+v),
    'U+': (m-n)*(u-v) + I*(m+n)*(u+v), 'U-': (m-n)*(u-v) - I*(m+n)*(u+v),
    'x+': m - I*n, 'x-': m + I*n,          # x = m/n = i, -i
    't+': u - I*v, 't-': u + I*v,
}
LAB = list(FORMS)
GR = LAB[:8]
BIDEG = {l: ((1, 1) if l in GR else ((1, 0) if l[0] == 'x' else (0, 1))) for l in LAB}

# sanity: products are the five forms (up to the constants noted)
F0 = sp.expand(FORMS['0+']*FORMS['0-']); F8 = sp.expand(FORMS['8+']*FORMS['8-'])
L = sp.expand(FORMS['L+']*FORMS['L-']); U = sp.expand(FORMS['U+']*FORMS['U-'])
S = m**2 + n**2
assert sp.expand(F0 - (m**2*v**2 + n**2*u**2)) == 0
assert sp.expand(F8 - (n**2*v**2 + m**2*u**2)) == 0
F4rep = S*(u**2+v**2)/2                      # repository's F4 (G1_FULL_SYSTEM.md)
assert sp.expand(L - 4*(F4rep - 2*m*n*u*v)) == 0      # 4 * repository's L
assert sp.expand(U - 4*(F4rep + 2*m*n*u*v)) == 0
assert sp.expand(FORMS['x+']*FORMS['x-'] - S) == 0
print('forms: F0, F8 as in G1_FULL_SYSTEM; L, U = 4 * repository L, U; (x+)(x-) = m^2+n^2; F4 = 2(m^2+n^2)(u^2+v^2) ~ repository F4 * 4')

# affine charts would miss infinity; work with the exact resultant in homogeneous coordinates
def inter_poly(a, b):
    """Binary form in (m,n) whose zeros are the x-coordinates of the points of curve a ∩ curve b.
    For a graph or t-fibre a, b we eliminate (u:v) by the resultant of the two forms linear in (u,v)."""
    fa, fb = FORMS[a], FORMS[b]
    da, db = BIDEG[a][1], BIDEG[b][1]
    if da == 1 and db == 1:
        # fa = A u + B v, fb = C u + D v  ->  res = A D - B C
        A, B = sp.Poly(fa, u, v).coeff_monomial(u), sp.Poly(fa, u, v).coeff_monomial(v)
        C, D = sp.Poly(fb, u, v).coeff_monomial(u), sp.Poly(fb, u, v).coeff_monomial(v)
        return sp.expand(A*D - B*C)
    return None

results = {}
exact_counts = {}
for a, b in itertools.combinations(LAB, 2):
    (a1, a2), (b1, b2) = BIDEG[a], BIDEG[b]
    inum = a1*b2 + a2*b1          # intersection number
    if inum == 0:
        exact_counts[(a, b)] = 0
        continue
    if a in GR and b in GR:
        r = inter_poly(a, b)
        P = sp.Poly(r, m, n)
        assert P.total_degree() == 2 and not P.is_zero
        # binary quadratic A m^2 + B mn + C n^2: distinct roots iff B^2 - 4AC != 0
        A_ = P.coeff_monomial(m**2); B_ = P.coeff_monomial(m*n); C_ = P.coeff_monomial(n**2)
        disc = sp.simplify(B_**2 - 4*A_*C_)
        assert disc != 0, (a, b)
        exact_counts[(a, b)] = 2
        results[(a, b)] = r
    else:
        exact_counts[(a, b)] = 1      # intersection number 1: one transversal point
print('exact: every pair of distinct graphs meets in 2 distinct points (discriminant != 0): 28 pairs; graph/fibre and '
      'x-fibre/t-fibre pairs meet in 1 point (intersection number 1); same-direction fibres are disjoint')

# exact triple points among graphs: common zeros of r_ab and r_ac (graph a is a graph of a Moebius map, so x determines t)
def common_deg(r1, r2):
    g = sp.gcd(sp.Poly(r1.subs(n, 1), m, domain='QQ_I'), sp.Poly(r2.subs(n, 1), m, domain='QQ_I'))
    dg = g.degree()
    # point at infinity m:n = 1:0 common?
    inf = (sp.expand(r1.subs({m: 1, n: 0})) == 0) and (sp.expand(r2.subs({m: 1, n: 0})) == 0)
    return dg + (1 if inf else 0)

ntriple_graphs = 0
for a, b, c in itertools.combinations(GR, 3):
    d = common_deg(results[(a, b)], results[(a, c)])
    ntriple_graphs += d
print('exact: points common to three graphs:', ntriple_graphs)

# graph pair meeting on an x-fibre: r_ab vanishes at m = i n or m = -i n
# graph pair meeting on a t-fibre: substitute u = i v (resp. -i v) into both forms -> linear forms in (m,n); common zero iff det = 0
on_fibre = collections.Counter()
for a, b in itertools.combinations(GR, 2):
    r = results[(a, b)]
    for lab, val in (('x+', I), ('x-', -I)):
        if sp.expand(r.subs({m: val, n: 1})) == 0:
            on_fibre[(a, b, lab)] += 1
    for lab, val in (('t+', I), ('t-', -I)):
        fa = sp.expand(FORMS[a].subs({u: val, v: 1})); fb = sp.expand(FORMS[b].subs({u: val, v: 1}))
        Pa, Pb = sp.Poly(fa, m, n), sp.Poly(fb, m, n)
        det = sp.expand(Pa.coeff_monomial(m)*Pb.coeff_monomial(n) - Pa.coeff_monomial(n)*Pb.coeff_monomial(m))
        if det == 0:
            on_fibre[(a, b, lab)] += 1
print('exact: (graph, graph, fibre) triples through a common point: %d' % len(on_fibre))
print('       pairs involved:', sorted(set((a[0], b[0]) for a, b, _ in on_fibre)))
# x-fibre ∩ t-fibre lies on a graph?
xt_on_graph = 0
for xl, xv in (('x+', I), ('x-', -I)):
    for tl, tv in (('t+', I), ('t-', -I)):
        for g in GR:
            if sp.expand(FORMS[g].subs({m: xv, n: 1, u: tv, v: 1})) == 0:
                xt_on_graph += 1
print('exact: graphs through an x-fibre ∩ t-fibre point:', xt_on_graph)

# four-fold points: two graphs and two fibres (x and t) at one point would need a graph through x∩t: excluded above;
# three graphs: excluded above; so multiplicity <= 3.

# numerical location of all points, to attach labels (counts certified above)
def num_points():
    pts = []
    def close(p, q):
        def d(a, b):
            if a is None or b is None:
                return 0 if a is None and b is None else 1
            return abs(a-b)
        return d(p[0], q[0]) < mp.mpf(10)**-40 and d(p[1], q[1]) < mp.mpf(10)**-40
    def add(p, lab):
        for q in pts:
            if close(q[0], p):
                q[1].add(lab); return
        pts.append([p, {lab}])
    # graph t = g(x): from form A u + B v = 0 with A, B linear in (m, n)
    def tval(g, xv):
        P = sp.Poly(FORMS[g], u, v)
        A, B = P.coeff_monomial(u), P.coeff_monomial(v)
        if xv is None:
            Av = complex(sp.N(sp.Poly(A, m, n).coeff_monomial(m), 70)); Bv = complex(sp.N(sp.Poly(B, m, n).coeff_monomial(m), 70))
            Av = mp.mpc(sp.N(sp.Poly(A, m, n).coeff_monomial(m), 70)); Bv = mp.mpc(sp.N(sp.Poly(B, m, n).coeff_monomial(m), 70))
        else:
            Av = mp.mpc(sp.N(A.subs({m: 1, n: 1}), 5)) * 0
            Af = sp.lambdify((m, n), A, 'mpmath'); Bf = sp.lambdify((m, n), B, 'mpmath')
            Av, Bv = mp.mpc(Af(xv, 1)), mp.mpc(Bf(xv, 1))
        # A u + B v = 0 -> t = u/v = -B/A
        if abs(Av) < mp.mpf(10)**-50:
            return None
        return -Bv/Av
    for (a, b), r in results.items():
        P = sp.Poly(r, m, n)
        A_ = complex(0)
        cs = [mp.mpc(sp.N(P.coeff_monomial(mon), 70)) for mon in (m**2, m*n, n**2)]
        if abs(cs[0]) < mp.mpf(10)**-50:
            xs = [None, -cs[2]/cs[1]]
        else:
            xs = list(mp.polyroots(cs, maxsteps=200, extraprec=200))
        for xv in xs:
            ta = tval(a, xv); tb = tval(b, xv)
            assert (ta is None and tb is None) or (ta is not None and tb is not None and abs(ta-tb) < mp.mpf(10)**-40), (a, b, xv, ta, tb)
            add((xv, ta), a); add((xv, ta), b)
    # fibres
    for xl, xv in (('x+', mp.mpc(0, 1)), ('x-', mp.mpc(0, -1))):
        for tl, tv in (('t+', mp.mpc(0, 1)), ('t-', mp.mpc(0, -1))):
            add((xv, tv), xl); add((xv, tv), tl)
    for q in pts:
        xv, tv = q[0]
        for xl, xx in (('x+', mp.mpc(0, 1)), ('x-', mp.mpc(0, -1))):
            if xv is not None and abs(xv-xx) < mp.mpf(10)**-40:
                q[1].add(xl)
        for tl, tt in (('t+', mp.mpc(0, 1)), ('t-', mp.mpc(0, -1))):
            if tv is not None and abs(tv-tt) < mp.mpf(10)**-40:
                q[1].add(tl)
    # graph ∩ fibre points not yet found
    for g in GR:
        for xl, xv in (('x+', mp.mpc(0, 1)), ('x-', mp.mpc(0, -1))):
            add((xv, tval(g, xv)), g); add((xv, tval(g, xv)), xl)
        # t-fibre: solve for x
        for tl, tv in (('t+', mp.mpc(0, 1)), ('t-', mp.mpc(0, -1))):
            P = sp.Poly(FORMS[g], m, n)
            Af = sp.lambdify((u, v), P.coeff_monomial(m), 'mpmath'); Bf = sp.lambdify((u, v), P.coeff_monomial(n), 'mpmath')
            Av, Bv = mp.mpc(Af(tv, 1)), mp.mpc(Bf(tv, 1))
            xv = None if abs(Av) < mp.mpf(10)**-50 else -Bv/Av
            add((xv, tv), g); add((xv, tv), tl)
    for q in pts:
        xv, tv = q[0]
        for xl, xx in (('x+', mp.mpc(0, 1)), ('x-', mp.mpc(0, -1))):
            if xv is not None and abs(xv-xx) < mp.mpf(10)**-40:
                q[1].add(xl)
        for tl, tt in (('t+', mp.mpc(0, 1)), ('t-', mp.mpc(0, -1))):
            if tv is not None and abs(tv-tt) < mp.mpf(10)**-40:
                q[1].add(tl)
    return [(q[0], frozenset(q[1])) for q in pts if len(q[1]) >= 2]

PTS = num_points()
# consistency with the exact counts
for a, b in itertools.combinations(LAB, 2):
    c = sum(1 for _, labs in PTS if a in labs and b in labs)
    assert c == exact_counts[(a, b)], (a, b, c, exact_counts[(a, b)])
mult = collections.Counter(len(labs) for _, labs in PTS)
print('numerical incidence (agrees with every exact pair count):', len(PTS), 'points, multiplicities', dict(mult))
typ = collections.Counter()
for _, labs in PTS:
    key = tuple(sorted(l[0] for l in labs))
    typ[key] += 1
for k, c in sorted(typ.items()):
    print('   curves of types %s: %d points' % (k, c))

# ---------------------------------------------------------------------------------------------------------
# covers: G-dual = group of characters = subsets T of the 12 curves with even bidegree; inertia of curve c is the
# functional T -> [c in T].
def span(gens):
    G = {frozenset()}
    for g in gens:
        G |= {h ^ g for h in G}
    return G
P2 = lambda j: frozenset({j+'+', j+'-'})
COV = {
    'X5': span([P2(j) for j in '08LU'] + [P2('x') | P2('t')]),
    'X_exc': span([P2(j) for j in '08LUxt']),
}
allT = []
for r in range(13):
    for T in itertools.combinations(LAB, r):
        a = sum(BIDEG[l][0] for l in T); b = sum(BIDEG[l][1] for l in T)
        if a % 2 == 0 and b % 2 == 0:
            allT.append(frozenset(T))
COV['X_max'] = set(allT)
assert len(COV['X5']) == 32 and len(COV['X_exc']) == 64 and len(COV['X_max']) == 1024

def h_neg(a, b):
    """h^0, h^1, h^2 of O(-a,-b) on P^1 x P^1, a, b >= 0 (Kunneth)."""
    def h0(d): return d + 1 if d >= 0 else 0
    def h1(d): return -d - 1 if d <= -2 else 0
    return (h0(-a)*h0(-b), h0(-a)*h1(-b) + h1(-a)*h0(-b), h1(-a)*h1(-b))

def rank2(vecs):
    basis = []
    for w in vecs:
        for bb in basis:
            w = min(w, w ^ bb)
        if w:
            basis.append(w)
    return len(basis)

print()
for name, G in COV.items():
    Gs = sorted(G, key=lambda T: sorted(T))
    N = len(G)
    h = [0, 0, 0]
    q_by = []
    for T in G:
        a = sum(BIDEG[l][0] for l in T)//2; b = sum(BIDEG[l][1] for l in T)//2
        hh = h_neg(a, b)
        for i in range(3):
            h[i] += hh[i]
        if hh[1]:
            q_by.append(T)
    chi = h[0] - h[1] + h[2]
    # total branch divisor class: each curve with nonzero inertia
    inert = {l: sum(1 << i for i, T in enumerate(Gs) if l in T) for l in LAB}
    br = [l for l in LAB if inert[l]]
    A = sum(BIDEG[l][0] for l in br); B = sum(BIDEG[l][1] for l in br)
    Kc = (-2 + sp.Rational(A, 2), -2 + sp.Rational(B, 2))
    K2 = N * 2 * Kc[0] * Kc[1]
    # singular points and topological Euler number of the normal cover
    # strata: open part, curves minus special points, special points
    e_union = sum(2 for l in br) - sum(len([l for l in labs if inert[l]]) - 1 for _, labs in PTS
                                        if len([l for l in labs if inert[l]]) >= 2)
    e_open = 4 - e_union
    spec = [(p, frozenset(l for l in labs if inert[l])) for p, labs in PTS]
    spec = [(p, labs) for p, labs in spec if len(labs) >= 2]
    curve_open = sum(2 - sum(1 for _, labs in spec if l in labs) for l in br)
    e = N * e_open + (N // 2) * curve_open
    nodes = 0
    for _, labs in spec:
        rk = rank2([inert[l] for l in labs])
        e += N // (2 ** rk)
        k = len(labs)
        if k == 2 and rk == 1:
            nodes += N // 2          # w^2 = ab
        elif k == 3:
            assert rk == 3
            nodes += N // 8          # z3^2 = alpha z1^2 + beta z2^2: A1
        elif k == 2 and rk == 2:
            pass                     # smooth
        else:
            raise ValueError
    c2 = e + nodes                   # each A1 replaced by a P^1
    print('%s: |G| = %d; h^0, h^1, h^2 of O_X (normal cover, Pardini) = %s; q = %d, p_g = %d, chi = %d'
          % (name, N, h, h[1], h[2], chi))
    print('   characters with h^1(-L_T) != 0: %d' % len(q_by))
    print('   K = pull-back of O(%s,%s); K^2 = %s; A1 points: %d; e(normal) = %d; e(resolution) = c2 = %d; '
          '12 chi - K^2 = %s  -> Noether %s' % (Kc[0], Kc[1], K2, nodes, e, c2, 12*chi - K2,
                                                 'holds' if 12*chi - K2 == c2 else 'FAILS'))
    if name == 'X_exc':
        # involution tau = sigma_x sigma_t: fixed points = points whose stabiliser contains tau
        pass

# fibre genus by Riemann-Hurwitz for a (Z/2)^r cover of P^1 with B branch points
def genus(r, B):
    return 1 + (2**r) * (-2 + sp.Rational(B, 2)) / 2
print()
print('Riemann-Hurwitz, (Z/2)^5 cover of P^1 with 10 branch points: genus', genus(5, 10))
print('                 (Z/2)^4 with 16: %s; (Z/2)^5 with 16: %s; (Z/2)^5 with 18: %s' % (genus(4, 16), genus(5, 16), genus(5, 18)))

# ---------------------------------------------------------------------------------------------------------
# pencils of (1,1)-curves through two of the special points (not on a common fibre)
def same_coord(z1, z2):
    if z1 is None or z2 is None:
        return z1 is None and z2 is None
    return abs(z1 - z2) < mp.mpf(10)**-40

def pencil_genus(G, pa, la, pb, lb):
    Gs = sorted(G, key=lambda T: sorted(T))
    inert = {l: sum(1 << i for i, T in enumerate(Gs) if l in T) for l in LAB}
    br = []      # inertia elements of the branch points of the general member C (a smooth rational curve)
    for l in LAB:
        if not inert[l]:
            continue
        inum = 2 if l in GR else 1
        k = inum - (l in la) - (l in lb)
        assert k >= 0
        br += [inert[l]] * k
    for labs in (la, lb):
        s = 0
        for l in labs:
            s ^= inert[l]
        if s:
            br.append(s)     # the exceptional curve over a base point is branched with this inertia
    r = rank2(br)
    return genus(r, len(br))

dist = collections.Counter()
low = []
for (pa, la), (pb, lb) in itertools.combinations(PTS, 2):
    if same_coord(pa[0], pb[0]) or same_coord(pa[1], pb[1]):
        continue
    g5 = pencil_genus(COV['X5'], pa, la, pb, lb)
    ge = pencil_genus(COV['X_exc'], pa, la, pb, lb)
    dist[(g5, ge)] += 1
    if g5 == 49:
        low.append((sorted(la), sorted(lb), ge))
print()
print('pencils of (1,1)-curves with two base points among the special points, not on a common fibre: %d' % sum(dist.values()))
for k, c in sorted(dist.items()):
    print('   genus %s on X5, %s on X_exc: %d' % (k[0], k[1], c))
for la, lb, ge in low:
    print('   genus 49 on X5:', la, lb, '-> X_exc genus', ge)
# rulings
for name, G in (('X5', COV['X5']), ('X_exc', COV['X_exc'])):
    Gs = sorted(G, key=lambda T: sorted(T))
    inert = {l: sum(1 << i for i, T in enumerate(Gs) if l in T) for l in LAB}
    brx = [inert[l] for l in LAB if inert[l] and (l in GR or l[0] == 't')]
    print('%s: x-ruling: %d branch points, group rank %d, genus %s' % (name, len(brx), rank2(brx), genus(rank2(brx), len(brx))))
