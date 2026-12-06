"""Written by an AI model (g2), not read by a person.
d = 8, K0 = two parallel rows (a, b) (or columns), totally even.  The six forms satisfy exactly: the two row (Klein)
relations, built into the parametrisation l_{r,j} o f = h_r^2 Q_j(tau_r)^2 (Q = X, Z, Y; Lemma C (b)), and the
parallel relation (Lemma PL): h_a^2 D4(tau_a) = h_b^2 D4(tau_b), D4 = tau0 tau1 (tau0^2 - tau1^2).
(deg h, deg tau) = (2, 1) or (0, 2); (1, 1) for both is excluded by Lemma PL.  Normalisation: tau_a = (t, s) if
deg 1 (h_a: first non-zero coefficient 1), else tau_a = (A t^2 + B s^2, C t^2 + D s^2) with A = 1 or (A, C) = (0, 1)
and h_a = 1 (scaling: then the overall scale sits in tau_a; we fix it by A = 1 / C = 1 only, so a residual
1-parameter scaling acts when deg tau_a = 2 -- genuine solutions are then 1-dimensional orbits: we report the
dimension and classify components by the rank / base point / composite tests of star_k.py).
usage: k8par.py rowa rowb p   (rows given by their index i in {-1, 0, 1})"""
import sys, itertools, random, time
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] / 'q1'))
from sage.all__sagemath_singular import PolynomialRing, QQ, GF, matrix
ra, rb = int(sys.argv[1]), int(sys.argv[2]); P0 = int(sys.argv[3]) if len(sys.argv) > 3 else 0
F0 = GF(P0) if P0 else QQ
def XYZ(u, v): return (u ** 2 - 2 * u * v - v ** 2, u ** 2 + 2 * u * v - v ** 2, u ** 2 + v ** 2)
def D4(u, v): return u * v * (u ** 2 - v ** 2)
def build(da, db, na, nb):
    names = ['A', 'B', 'C', 'D', 'h0', 'h1', 'h2', 'a0', 'a1', 'a2', 'a3', 'a4', 'a5', 'k0', 'k1', 'k2', 'z', 't', 's']
    R = PolynomialRing(F0, names, order='degrevlex'); G = R.gens_dict(); t, s = G['t'], G['s']
    eqs = []; rab = R(1)
    if da == 1:
        tau_a = (t, s); hv = [G['h0'], G['h1'], G['h2']]; h_a = hv[0] * t ** 2 + hv[1] * t * s + hv[2] * s ** 2
        eqs += hv[:na] + [hv[na] - 1] + [G['A'], G['B'], G['C'], G['D']]
    else:
        tau_a = (G['A'] * t ** 2 + G['B'] * s ** 2, G['C'] * t ** 2 + G['D'] * s ** 2); h_a = R(1)
        eqs += [G['h0'], G['h1'], G['h2']] + ([G['A'] - 1] if na == 0 else [G['A'], G['C'] - 1])
        rab *= (G['A'] * G['D'] - G['B'] * G['C'])
    if db == 1:
        tau_b = (G['a0'] * t + G['a1'] * s, G['a2'] * t + G['a3'] * s); kv = [G['k0'], G['k1'], G['k2']]
        h_b = kv[0] * t ** 2 + kv[1] * t * s + kv[2] * s ** 2
        eqs += [G['a4'], G['a5']]; rab *= (G['a0'] * G['a3'] - G['a1'] * G['a2'])
    else:
        tau_b = (G['a0'] * t ** 2 + G['a1'] * t * s + G['a2'] * s ** 2, G['a3'] * t ** 2 + G['a4'] * t * s + G['a5'] * s ** 2)
        h_b = G['k0']; eqs += [G['k1'], G['k2']]
        M = matrix(R, [[G['a0'], G['a1'], G['a2'], 0], [0, G['a0'], G['a1'], G['a2']], [G['a3'], G['a4'], G['a5'], 0], [0, G['a3'], G['a4'], G['a5']]])
        rab *= M.det() * G['k0']
    rel = h_a ** 2 * D4(*tau_a) - h_b ** 2 * D4(*tau_b)
    eqs += [rel.coefficient({t: 8 - j, s: j}) for j in range(9)]
    eqs.append(G['z'] * rab - 1)
    Xa, Ya, Za = XYZ(*tau_a); Xb, Yb, Zb = XYZ(*tau_b)
    forms = [(h_a * q) ** 2 for q in (Xa, Za, Ya)] + [(h_b * q) ** 2 for q in (Xb, Zb, Yb)]
    return R, R.ideal([e for e in eqs if e != 0]), forms
def classify(P, R, forms):
    G = R.gens_dict(); names = [str(v) for v in R.gens()]
    R2 = PolynomialRing(R.base_ring(), names + ['T', 'W2'], order='degrevlex'); G2 = R2.gens_dict()
    Pj = R2.ideal([R2(str(g)) for g in P.gens()]); fs = [R2(str(f)) for f in forms]
    M = matrix(R2, [[f.coefficient({G2['t']: 8 - j, G2['s']: j}) for j in range(9)] for f in fs])
    low = all(M.matrix_from_rows_and_columns(list(r3), list(c3)).det() in Pj
              for r3 in [(0, 2, 3), (0, 2, 5), (0, 1, 3)] for c3 in itertools.combinations(range(9), 3))
    if low: return 'rank<=2'
    if not (Pj + R2.ideal([f.subs({G2['t']: G2['T'], G2['s']: 1}) for f in fs])).is_one(): return 'base point'
    if not (Pj + R2.ideal([f.subs({G2['t']: 1, G2['s']: 0}) for f in fs])).is_one(): return 'base point'
    comp = True
    for _ in range(2):
        t1 = R.base_ring()(random.randrange(2, 1000)); ev = lambda f, x: f.subs({G2['t']: x, G2['s']: 1})
        eqs = [ev(fs[0], t1) * ev(f, G2['T']) - ev(f, t1) * ev(fs[0], G2['T']) for f in fs[1:]]
        if (Pj + R2.ideal(eqs) + R2.ideal([G2['W2'] * (G2['T'] - t1) - 1])).is_one(): comp = False
    return 'composite' if comp else 'CANDIDATE'
t0 = time.time(); cand = 0
print('two parallel rows', ra, rb, 'field', F0); sys.stdout.flush()
for da, db in ((1, 2), (2, 1), (2, 2)):
    for na in (range(3) if da == 1 else range(2)):
        R, I, forms = build(da, db, na, 0)
        if I.is_one(): print('  case', (da, db, na), 'UNIT'); continue
        res = []
        for Pr in I.minimal_associated_primes():
            dm = Pr.dimension() - 2
            if dm > (1 if da == 2 else 0): res.append('dim%d' % dm); continue
            res.append(('dim%d ' % dm) + classify(Pr, R, forms))
        print('  case', (da, db, na), res, '(%.0f s)' % (time.time() - t0)); sys.stdout.flush()
        cand += sum(1 for x in res if 'CANDIDATE' in x)
print('RESULT: %d candidate components' % cand)
