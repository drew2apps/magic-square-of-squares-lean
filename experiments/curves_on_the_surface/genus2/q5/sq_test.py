"""Written by an AI model (g2), not read by a person.
Anti-invariant symmetric 2-differentials on Z, via squares: if sigma != 0 is anti-invariant (iota^* sigma = -sigma),
then sigma^2 is a non-zero iota-invariant symmetric 4-differential on Z (an orbifold 4-differential of (V, nodes))
which is pointwise the square of a quadratic form in the tangent direction.  The invariant space is the sum over the
characters T with h_T(4) != 0 (orbi_count.py m=4: trivial (6) and ten |T| = 2 characters (1 each)).  We compute a
basis of each h_T(4) modulo p, evaluate every basis section at points of V(F_p) (x = (E, al, be) with all nine cell
forms squares, z_c = chosen square roots, f_T = prod z_c) as binary quartics in the tangent direction, and solve for
the coefficient vectors a in F_p^16 (projective) such that sum a_i Q_i is a perfect square at every sampled point:
unknowns a (16) and one quadratic form per point, Groebner basis over F_p.  EVIDENCE (mod p; exactness of the
basis over Q not checked).  Also: sigma invariant (m = 2) is impossible since h(2) = 0 for all characters."""
import sys, itertools, random
from sage.all__sagemath_singular import PolynomialRing, GF, matrix, vector
import orbi_count as oc
P = oc.P; F = oc.F; CELLS = oc.CELLS
m = 4
# characters with nonzero h at m = 4 (from count_m4.txt, expanded by D4)
Tlist = [()]
Tlist += [((-1, -1), (0, 0)), ((-1, 1), (0, 0)), ((1, -1), (0, 0)), ((1, 1), (0, 0))]
Tlist += [((-1, -1), (1, 1)), ((-1, 1), (1, -1))]
Tlist += [((-1, 0), (0, 0)), ((1, 0), (0, 0)), ((0, -1), (0, 0)), ((0, 1), (0, 0))]

def basis(T):
    """kernel basis (mod p) of the linear conditions for character T; returns list of dicts {(xmono, wmono): coeff}
    reduced modulo the (x.w)-multiples by taking the images N(x; x cross v) later (we keep N)."""
    T = set(T)
    ec = {c: (m + (1 if c in T else 0)) // 2 for c in CELLS}
    ax = sum(ec.values()) - 2 * m - len(T) // 2
    xm = oc.monomials(ax); wm = oc.monomials(m)
    cols = [(a, b) for a in xm for b in wm]
    rows = []
    for c in CELLS:
        req = {}
        for k in range(m + 1):
            r = ec[c] - ((k + (1 if c in T else 0)) // 2)
            if r > 0: req[k] = r
        if not req: continue
        imgs, _, _ = oc.images(c, ax, m, max(req.values()))
        eqs = {}
        for col, d in enumerate(imgs):
            for (k, i, ps, pt), cf in d.items():
                if k in req and i < req[k]: eqs.setdefault((k, i, ps, pt), {})[col] = cf
        rows += list(eqs.values())
    M = matrix(F, len(rows), len(cols), sparse=True)
    for r, d in enumerate(rows):
        for col, cf in d.items(): M[r, col] = cf
    K = M.right_kernel().basis()
    return ax, cols, K, ec

R5 = PolynomialRing(F, 'x0,x1,x2,v0,v1,v2'); x0, x1, x2, v0, v1, v2 = R5.gens()
X = [x0, x1, x2]; V = [v0, v1, v2]
W = [X[1] * V[2] - X[2] * V[1], X[2] * V[0] - X[0] * V[2], X[0] * V[1] - X[1] * V[0]]
secs = []
for T in Tlist:
    ax, cols, K, ec = basis(T)
    for vec in K:
        Npol = sum(vec[j] * (X[0] ** a[0] * X[1] ** a[1] * X[2] ** a[2]) * (W[0] ** b[0] * W[1] ** b[1] * W[2] ** b[2])
                   for j, (a, b) in enumerate(cols) if vec[j] != 0)
        if Npol == 0: continue        # an (x.w)-multiple: zero section
        secs.append((T, Npol, ec))
    print('T =', T, ': kernel dim', len(K), ' nonzero sections so far', len(secs)); sys.stdout.flush()
# remove linear dependencies among the N(x; x cross v) within each character
import collections
byT = collections.defaultdict(list)
for T, Npol, ec in secs: byT[T].append((Npol, ec))
final = []
for T, lst in byT.items():
    # independent modulo zero: row-reduce the coefficient vectors of the polynomials
    mons = sorted(set(mn for Npol, ec in lst for mn in Npol.monomials()))
    Mx = matrix(F, [[Npol.monomial_coefficient(mn) for mn in mons] for Npol, ec in lst])
    piv = Mx.transpose().pivots()
    for i in piv: final.append((T, lst[i][0], lst[i][1]))
print('independent sections:', len(final), collections.Counter(len(T) for T, _, _ in final)); sys.stdout.flush()

def sqrt_mod(a):
    a = F(a)
    if a == 0: return F(0)
    if not a.is_square(): return None
    return a.sqrt()
rng = random.Random(20261203)
pts = []
while len(pts) < 14:
    x = [F(rng.randrange(P)) for _ in range(3)]
    ls = {c: x[0] + c[0] * x[1] + c[1] * x[2] for c in CELLS}
    zs = {c: sqrt_mod(l) for c, l in ls.items()}
    if any(z is None or z == 0 for z in zs.values()): continue
    pts.append((x, zs, ls))
na = len(final)
import pickle
pickle.dump([(T, str(Npol), ec) for T, Npol, ec in final], open('m4_basis_modp.pkl', 'wb'))
def square_conditions(g):
    g0, g1, g2, g3, g4 = g
    return [g1 * (4 * g0 * g2 - g1 ** 2) - 8 * g0 ** 2 * g3, (4 * g0 * g2 - g1 ** 2) ** 2 - 64 * g0 ** 3 * g4,
            g3 * (4 * g4 * g2 - g3 ** 2) - 8 * g4 ** 2 * g1, (4 * g4 * g2 - g3 ** 2) ** 2 - 64 * g4 ** 3 * g0]
Ru = PolynomialRing(F, 'uu,ww'); uu, ww = Ru.gens()
e1 = [F(1), F(2), F(5)]; e2 = [F(3), F(-1), F(7)]
vdir = [uu * e1[i] + ww * e2[i] for i in range(3)]
Mpts = []
for j, (x, zs, ls) in enumerate(pts):
    rows = []
    for i, (T, Npol, ec) in enumerate(final):
        fT = F(1)
        for c in T: fT *= zs[c]
        D = F(1)
        for c in CELLS: D *= ls[c] ** ec[c]
        val = Npol(x[0], x[1], x[2], vdir[0], vdir[1], vdir[2])
        q = Ru(val) * fT / D
        rows.append([q.monomial_coefficient(uu ** (4 - dd) * ww ** dd) for dd in range(5)])
    Mpts.append(matrix(F, rows).transpose())      # 5 x na
def run_subspace(idx, npts, label):
    Ra = PolynomialRing(F, ['a%d' % i for i in idx], order='degrevlex')
    A = Ra.gens()
    eqs = []
    for j in range(npts):
        y = [sum(Mpts[j][dd, i] * A[k] for k, i in enumerate(idx)) for dd in range(5)]
        eqs += square_conditions(y)
    found = []
    for k0 in range(len(idx)):
        I = Ra.ideal(eqs + [A[k] for k in range(k0)] + [A[k0] - 1])
        if not I.is_one(): found.append((idx[k0], I.dimension()))
    print('  %s (%d sections, %d points): %s' % (label, len(idx), npts, 'no perfect square' if not found else 'SQUARES %s' % found))
    sys.stdout.flush()
    return found
triv = [i for i, (T, _, _) in enumerate(final) if len(T) == 0]
run_subspace(triv, 8, 'trivial character')
for i, (T, _, _) in enumerate(final):
    if len(T) == 2: run_subspace(triv + [i], 10, 'trivial + T=%s' % (T,))
res = run_subspace(list(range(na)), 12, 'ALL 16')
print('RESULT (EVIDENCE, mod p): ' + ('no non-zero perfect square in the invariant 4-space: h^0(Z, S^2 Omega_Z)^- = 0' if not res else 'squares found: %s' % res))
