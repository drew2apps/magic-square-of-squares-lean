"""Written by an AI model (g2), not read by a person.
Exact test of a genus-2 configuration (h = 0) of shape (0,1)-cell/pair/grid or (0,2)-I/II/III (Lemma K2, G2.md 10.1)
in plane degree d, using the squaring structure: the class K_0 (u = {}) contains three non-concurrent cells c1, c2, c3,
so l_ci o f = s_i^2 (deg s_i = d/2); every cell c is l_c = sum_i lam_i^c l_ci, hence
   K_0 cells:  sum_i lam_i^c s_i^2 = s_c^2,       odd cells:  sum_i lam_i^c s_i^2 = g_{u_c} t_c^2,
g_u = prod_{p in u} (t - p) over the finite odd points, deg t_c <= (d - |u_c|)/2.  Odd points normalised: p0 = 0,
p1 = infinity, p2 = 1, the others unknowns.  Scaling: the first non-zero coefficient of t_a (a fixed odd cell) is 1
(case split).  Non-degeneracy (Rabinowitsch): odd points distinct and distinct from 0, 1.  Any solution is a genus-2
curve of degree <= d (Lemma A; a common factor of the s_i only lowers d and keeps the odd sets).
Groebner bases over Q (Singular std via passagemath): EXACT.  usage: k2sys.py configfile index d [timeout]"""
import sys, json, time, itertools
from fractions import Fraction as Fr
sys.path.insert(0, '../q1')
from g2lib import CELLS, GRID, allowed_vsets
from sage.all__sagemath_singular import PolynomialRing, QQ, matrix, vector
AV = allowed_vsets()

def setup(vidx, d):
    vsets = [AV[k] for k in vidx]; b = len(vsets)
    u = {c: frozenset(k for k, vs in enumerate(vsets) if c in vs) for c in CELLS}
    K0 = [c for c in CELLS if not u[c]]
    trip = None
    for tr in itertools.combinations(K0, 3):
        if frozenset(tr) not in set(GRID): trip = tr; break
    assert trip is not None and d % 2 == 0
    return vsets, b, u, K0, trip

def lam(c, trip):
    M = matrix(QQ, [[1, ci[0], ci[1]] for ci in trip]).transpose()
    return list(M.solve_right(vector(QQ, [1, c[0], c[1]])))

def build(vidx, d, case):
    vsets, b, u, K0, trip = setup(vidx, d)
    e = d // 2
    names = []
    S = [['s%d_%d' % (i, k) for k in range(e + 1)] for i in range(3)]
    for x in S: names += x
    others0 = [c for c in K0 if c not in trip]
    SC = {c: ['q%d_%d' % (n, k) for k in range(e + 1)] for n, c in enumerate(others0)}
    for c in others0: names += SC[c]
    odd = [c for c in CELLS if u[c]]
    TC = {}
    for n, c in enumerate(odd):
        dt = (d - len(u[c])) // 2
        TC[c] = ['t%d_%d' % (n, k) for k in range(dt + 1)]
        names += TC[c]
    P = ['p%d' % k for k in range(3, b)]
    names += P + ['z', 'T']
    R = PolynomialRing(QQ, names, order='degrevlex')
    g = R.gens_dict()
    T = g['T']
    def poly(lst): return sum(g[v] * T ** k for k, v in enumerate(lst))
    s = [poly(x) for x in S]
    pts = {0: R(0), 1: None, 2: R(1)}
    for k in range(3, b): pts[k] = g['p%d' % k]
    eqs = []
    for c in CELLS:
        if c in trip: continue
        L = lam(c, trip)
        lhs = sum(L[i] * s[i] ** 2 for i in range(3))
        if c in K0: rhs = poly(SC[c]) ** 2
        else:
            gu = R(1)
            for k in u[c]:
                if pts[k] is not None: gu *= (T - pts[k])
            rhs = gu * poly(TC[c]) ** 2
        diff = lhs - rhs
        eqs += [diff.coefficient({T: k}) for k in range(d + 1)]
    # scaling / non-constancy: first non-zero coefficient of t_a is 1
    a = odd[0]; ta = TC[a]
    eqs += [g[ta[k]] for k in range(case)] + [g[ta[case]] - 1]
    # Rabinowitsch: odd points distinct, not 0, 1
    prod = R(1)
    fin = [pts[k] for k in range(b) if pts[k] is not None]
    for x, y in itertools.combinations(fin, 2): prod *= (x - y)
    eqs.append(g['z'] * prod - 1)
    eqs = [q for q in eqs if q != 0]
    # T only enters through coefficients already extracted: eliminate it from the ring by substitution check
    assert all(q.degree(T) == 0 for q in eqs)
    return R, eqs, len(ta)

def run(vidx, d):
    res = []
    R0, _, nt = build(vidx, d, 0)
    for case in range(nt):
        R, eqs = build(vidx, d, case)[:2]
        I = R.ideal(eqs)
        t0 = time.time()
        one = I.groebner_basis('libsingular:std') == [1] if False else I.is_one()
        res.append((case, one, round(time.time() - t0, 1)))
    return res

if __name__ == '__main__':
    f, idx, d = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    vidx = json.load(open(f))[idx][0]
    vs = [sorted(AV[k]) for k in vidx]
    print('config', f, idx, 'd =', d, 'v_P =', vs); sys.stdout.flush()
    res = run(vidx, d)
    ok = all(one for _, one, _ in res)
    print('  cases (first non-zero coefficient of t_a, unit ideal?, seconds):', res)
    print('  RESULT: %s' % ('NO CURVE (every case: unit ideal over Q)' if ok else 'SOLUTIONS POSSIBLE in some case'))
