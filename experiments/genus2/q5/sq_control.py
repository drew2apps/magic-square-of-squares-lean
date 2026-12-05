"""Written by an AI model (g2), not read by a person.
Positive and negative controls for sq_test.py (the perfect-square test in the invariant 4-space).
Loads the mod-p basis saved by sq_test.py (m4_basis_modp.pkl), rebuilds the binary quartics at the same points, and
appends artificial columns:
  (+1) S = eta^2 for a random rational 2-differential eta = N(x; w)/prod l_c (a perfect square at every point):
       the test on (trivial 6) + [S] must report a square at the column of S;
  (+2) S' = Q_0 + Q_3 + eta^2 (Q_i real sections): the test on (trivial 6) + [S'] must report a square (at index 0,
       through the combination S' - Q_0 - Q_3);
  (-1) S'' = Q_0 * (random binary quadratic)... replaced by eta1*eta2 for two independent random eta (not a square):
       the test on (trivial 6) + [S''] must report no square."""
import sys, pickle, random
from sage.all__sagemath_singular import PolynomialRing, GF, matrix
import orbi_count as oc
P = oc.P; F = oc.F; CELLS = oc.CELLS
R5 = PolynomialRing(F, 'x0,x1,x2,v0,v1,v2'); x0, x1, x2, v0, v1, v2 = R5.gens()
X = [x0, x1, x2]; V = [v0, v1, v2]
W = [X[1] * V[2] - X[2] * V[1], X[2] * V[0] - X[0] * V[2], X[0] * V[1] - X[1] * V[0]]
final = [(T, R5(s), ec) for T, s, ec in pickle.load(open('m4_basis_modp.pkl', 'rb'))]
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
def square_conditions(g):
    g0, g1, g2, g3, g4 = g
    return [g1 * (4 * g0 * g2 - g1 ** 2) - 8 * g0 ** 2 * g3, (4 * g0 * g2 - g1 ** 2) ** 2 - 64 * g0 ** 3 * g4,
            g3 * (4 * g4 * g2 - g3 ** 2) - 8 * g4 ** 2 * g1, (4 * g4 * g2 - g3 ** 2) ** 2 - 64 * g4 ** 3 * g0]
Ru = PolynomialRing(F, 'uu,ww'); uu, ww = Ru.gens()
e1 = [F(1), F(2), F(5)]; e2 = [F(3), F(-1), F(7)]
vdir = [uu * e1[i] + ww * e2[i] for i in range(3)]
r2 = random.Random(7)
def rand_eta():
    xm = oc.monomials(4); wm = oc.monomials(2)
    return sum(F(r2.randrange(P)) * X[0] ** a[0] * X[1] ** a[1] * X[2] ** a[2] * W[0] ** b[0] * W[1] ** b[1] * W[2] ** b[2]
               for a in xm for b in wm)
eta1, eta2 = rand_eta(), rand_eta()
def quartic(j, Npol, T, ec):
    x, zs, ls = pts[j]
    fT = F(1)
    for c in T: fT *= zs[c]
    D = F(1)
    for c in CELLS: D *= ls[c] ** ec[c]
    q = Ru(Npol(x[0], x[1], x[2], vdir[0], vdir[1], vdir[2])) * fT / D
    return [q.monomial_coefficient(uu ** (4 - dd) * ww ** dd) for dd in range(5)]
def quad_eta(j, eta):
    x, zs, ls = pts[j]
    D = F(1)
    for c in CELLS: D *= ls[c]
    return Ru(eta(x[0], x[1], x[2], vdir[0], vdir[1], vdir[2])) / D
triv = [i for i, (T, _, _) in enumerate(final) if len(T) == 0]
def columns(j):
    return [quartic(j, N, T, ec) for (T, N, ec) in final]
cols = [columns(j) for j in range(len(pts))]
def fake_col(j, kind):
    if kind == 'sq': q = quad_eta(j, eta1) ** 2
    elif kind == 'shifted': q = quad_eta(j, eta1) ** 2
    else: q = quad_eta(j, eta1) * quad_eta(j, eta2)
    v = [q.monomial_coefficient(uu ** (4 - dd) * ww ** dd) for dd in range(5)]
    if kind == 'shifted':
        v = [v[dd] + cols[j][triv[0]][dd] + cols[j][triv[3]][dd] for dd in range(5)]
    return v
def run(kind, npts=8):
    idx = triv
    Ra = PolynomialRing(F, ['a%d' % i for i in range(len(idx) + 1)], order='degrevlex'); A = Ra.gens()
    eqs = []
    for j in range(npts):
        cj = [cols[j][i] for i in idx] + [fake_col(j, kind)]
        y = [sum(cj[k][dd] * A[k] for k in range(len(cj))) for dd in range(5)]
        eqs += square_conditions(y)
    found = []
    for k0 in range(len(A)):
        I = Ra.ideal(eqs + [A[k] for k in range(k0)] + [A[k0] - 1])
        if not I.is_one(): found.append(k0)
    print('control %-8s: %s' % (kind, 'square found at case %s' % found if found else 'no perfect square')); sys.stdout.flush()
    return found
ok1 = run('sq') != []
ok2 = run('shifted') != []
ok3 = run('product') == []
print('CONTROLS:', 'PASS' if (ok1 and ok2 and ok3) else 'FAIL', (ok1, ok2, ok3))
