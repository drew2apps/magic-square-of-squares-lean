"""Written by an AI model (g2), not read by a person.
Klein-normalised exact test of a genus-2 configuration (h = 0, shapes with a class K_0 of totally even cells that
contains a grid line T0 = {i, m, k}, l_i + l_k = 2 l_m).  By Lemma C (b) the square roots on T0 are
h0 * (X, Z, Y)(tau), X = t^2 - 2t - 1, Y = t^2 + 2t - 1, Z = t^2 + 1 (X^2 + Y^2 = 2 Z^2), deg h0 + 2 deg tau = d/2;
for d/2 - 2 deg tau = deg h0 we split cases on deg tau = delta (here only delta = 1 is implemented: tau = t after a
Moebius change of the parameter; delta >= 2 is reported as NOT COVERED).  A fourth K_0 cell c4 (off T0) gives the
basis (l_i, l_k, l_c4); every other cell c: l_c = sum lam l_basis, and
   K_0 cells:  lam_i s_i^2 + lam_k s_k^2 + lam_4 s_4^2 = s_c^2;   odd cells: ... = g_{u_c} t_c^2,
with all odd points unknown (distinct: Rabinowitsch).  Odd cells with |u_c| = d impose only an open condition
(squarefree) and are dropped (any solution is then inspected).  Scaling: h0 has its top non-zero coefficient 1 (case
split).  Groebner bases over a field F (QQ: EXACT; GF(p): EVIDENCE).  usage: k2klein.py file index d [p]"""
import sys, json, time, itertools
sys.path.insert(0, '../q1')
from g2lib import CELLS, GRID, allowed_vsets
from sage.all__sagemath_singular import PolynomialRing, QQ, GF, matrix, vector
AV = allowed_vsets()

def mid(T):
    for m in T:
        o = [c for c in T if c != m]
        if (o[0][0] + o[1][0], o[0][1] + o[1][1]) == (2 * m[0], 2 * m[1]): return m, o[0], o[1]

def build(vidx, d, F, hcase, delta=1):
    vsets = [AV[k] for k in vidx]; b = len(vsets)
    u = {c: frozenset(k for k, vs in enumerate(vsets) if c in vs) for c in CELLS}
    K0 = [c for c in CELLS if not u[c]]
    T0 = next(T for T in GRID if T <= set(K0))
    m, ci, ck = mid(T0)
    c4 = next(c for c in K0 if c not in T0)
    basis = [ci, ck, c4]
    e = d // 2; dh = e - 2 * delta
    names = ['h%d' % k for k in range(dh + 1)] + ['w%d' % k for k in range(e + 1)]
    others = [c for c in CELLS if c not in (ci, ck, c4)]
    q = {}
    for n, c in enumerate(others):
        if c == m: continue
        if not u[c]: q[c] = ['q%d_%d' % (n, k) for k in range(e + 1)]
        elif len(u[c]) < d: q[c] = ['t%d_%d' % (n, k) for k in range((d - len(u[c])) // 2 + 1)]
        for v in q.get(c, []): names.append(v)
    used = sorted(set(k for c in q if u[c] for k in u[c]))
    P = {k: 'p%d' % k for k in used}
    names += [P[k] for k in used] + ['z', 'T']
    R = PolynomialRing(F, names, order='degrevlex'); g = R.gens_dict(); T = g['T']
    def poly(lst): return sum(g[v] * T ** k for k, v in enumerate(lst))
    h0 = poly(['h%d' % k for k in range(dh + 1)])
    X = T ** 2 - 2 * T - 1; Y = T ** 2 + 2 * T - 1; Z = T ** 2 + 1
    s = {ci: h0 * X, ck: h0 * Y, m: h0 * Z, c4: poly(['w%d' % k for k in range(e + 1)])}
    M = matrix(QQ, [[1, c[0], c[1]] for c in basis]).transpose()
    eqs = []
    for c in CELLS:
        if c in s: continue
        lam = M.solve_right(vector(QQ, [1, c[0], c[1]]))
        lhs = sum(F(lam[j]) * s[basis[j]] ** 2 for j in range(3))
        if c not in q: continue                    # |u_c| = d: open condition only
        if not u[c]: rhs = poly(q[c]) ** 2
        else:
            gu = R(1)
            for k in u[c]: gu *= (T - g[P[k]])
            rhs = gu * poly(q[c]) ** 2
        eqs += [(lhs - rhs).coefficient({T: k}) for k in range(d + 1)]
    # check of the middle cell: (h0 Z)^2 = (l_i + l_k)/2 composed: X^2 + Y^2 = 2 Z^2 holds identically
    assert X ** 2 + Y ** 2 - 2 * Z ** 2 == 0
    # scaling: top non-zero coefficient of h0 is 1 (hcase = its index from the top)
    top = dh - hcase
    eqs += [g['h%d' % k] for k in range(top + 1, dh + 1)] + [g['h%d' % top] - 1]
    prod = R(1)
    for a, bb in itertools.combinations(used, 2): prod *= (g[P[a]] - g[P[bb]])
    eqs.append(g['z'] * prod - 1)
    eqs = [x for x in eqs if x != 0]
    assert all(x.degree(T) == 0 for x in eqs)
    return R, eqs, dh, (T0, c4)

if __name__ == '__main__':
    f, idx, d = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    F = GF(int(sys.argv[4])) if len(sys.argv) > 4 else QQ
    vidx = json.load(open(f))[idx][0]
    print('config', f, idx, 'd =', d, 'field', F, 'v_P =', [sorted(AV[k]) for k in vidx]); sys.stdout.flush()
    res = []
    R, eqs, dh, info = build(vidx, d, F, 0)
    print('  T0, c4 =', info, ' variables', R.ngens(), ' equations', len(eqs)); sys.stdout.flush()
    for hc in range(dh + 1):
        R, eqs = build(vidx, d, F, hc)[:2]
        t0 = time.time(); one = R.ideal(eqs).is_one()
        res.append((hc, one, round(time.time() - t0, 1))); print('   h-case', res[-1]); sys.stdout.flush()
    ok = all(x[1] for x in res)
    print('  RESULT (delta = 1 only; %s): %s' % ('EXACT' if F == QQ else 'EVIDENCE mod p',
          'no solution' if ok else 'SOLUTIONS in some case'))
