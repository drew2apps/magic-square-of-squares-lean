"""Written by an AI model (g2), not read by a person.
d = 6: all rational sextics Gamma whose six cells of K0 are totally even (= twisted cubics on the K3 surface V_{K0}),
for a six-set K0 containing a totally even grid line.  Lemma C (b) at d = 6: on every totally even grid line
T = (o1, m, o2) the square roots are h_T (X, Z, Y)(tau_T) with h_T linear and tau_T a Moebius map (deg h + 2 deg tau = 3,
deg tau >= 1).  T1: tau = identity (fixes PGL_2), h1 = t + e1 s or h1 = s (scaling fixed).  T2 (if any, sharing a cell
with T1): tau2 = (a t + b s, c t + d s) with the (h2, tau2) ~ (l^-2 h2, l tau2) redundancy fixed by a case split
(first non-zero of a, b, c, d equal to 1), det tau2 != 0 (Rabinowitsch).  Other K0 cells: generic cubic forms.
Equations: agreement on the shared cell; every linear relation among the six forms l_c (c in K0) holds for the
squares.  Groebner basis over Q (EXACT): prints the dimension and the degree of each case.
usage: k0cubics.py "i,j;i,j;..." (the six cells of K0)"""
import sys, itertools, time
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] / 'q1'))
from g2lib import CELLS, GRID
from sage.all__sagemath_singular import PolynomialRing, QQ, matrix, vector

def mid(T):
    for m in T:
        o = [c for c in T if c != m]
        if (o[0][0] + o[1][0], o[0][1] + o[1][1]) == (2 * m[0], 2 * m[1]): return o[0], m, o[1]

def rank3(cells):
    return matrix(QQ, [[1, c[0], c[1]] for c in cells]).rank() == 3

def build(K0, hcase, tcase, F=QQ):
    import os
    if os.environ.get("K0P"): F = __import__("sage.all__sagemath_singular", fromlist=["GF"]).GF(int(os.environ["K0P"]))
    K0 = list(K0)
    klein = [T for T in GRID if T <= set(K0)]
    T1 = klein[0]
    T2 = next((T for T in klein[1:] if T & T1), None)
    names = ['e1', 'a', 'b', 'c', 'd', 'f0', 'f1']
    gen_cells = [c for c in K0 if c not in T1 and (T2 is None or c not in T2)]
    for n, c in enumerate(gen_cells): names += ['g%d_%d' % (n, k) for k in range(4)]
    names += ['z', 't', 's']
    R = PolynomialRing(F, names, order='degrevlex'); G = R.gens_dict(); t, s = G['t'], G['s']
    def XYZ(u, v): return (u ** 2 - 2 * u * v - v ** 2, u ** 2 + 2 * u * v - v ** 2, u ** 2 + v ** 2)
    S = {}
    h1 = t + G['e1'] * s if hcase == 0 else s
    o1, m1, o2 = mid(T1); X, Y, Z = XYZ(t, s)
    S[o1], S[m1], S[o2] = h1 * X, h1 * Z, h1 * Y
    eqs = []
    if hcase == 1: eqs.append(G['e1'])
    abcd = [G['a'], G['b'], G['c'], G['d']]
    if T2 is not None:
        tau = (G['a'] * t + G['b'] * s, G['c'] * t + G['d'] * s)
        h2 = G['f0'] * t + G['f1'] * s
        X2, Y2, Z2 = XYZ(*tau)
        p1, m2, p2 = mid(T2)
        val2 = {p1: h2 * X2, m2: h2 * Z2, p2: h2 * Y2}
        shared = next(iter(T1 & T2))
        # the shared cell: agreement (sign and constant absorbed: an automorphism of the conic moves it)
        diff = S[shared] - val2[shared]
        eqs += [diff.coefficient({t: 3 - k, s: k}) for k in range(4)]
        for cc, v in val2.items():
            if cc != shared: S[cc] = v
        eqs += [abcd[k] for k in range(tcase)] + [abcd[tcase] - 1]
        # non-degeneracy: det tau2 != 0 and h1, h2 without common root (else phi has a base point there: the only
        # possible common root of the three forms of T1 is the root of h1)
        res12 = (G['f1'] - G['e1'] * G['f0']) if hcase == 0 else G['f0']
        eqs.append(G['z'] * (G['a'] * G['d'] - G['b'] * G['c']) * res12 - 1)
    for n, c in enumerate(gen_cells):
        S[c] = sum(G['g%d_%d' % (n, k)] * t ** (3 - k) * s ** k for k in range(4))
    if T2 is None:
        # one Klein line only: tcase = index of a generic cell that does not vanish at the root r1 of h1 (else
        # every form vanishes at r1: a base point of phi)
        eqs += [G['a'], G['b'], G['c'], G['d'], G['f0'], G['f1']]
        if tcase >= len(gen_cells): eqs.append(R(1))
        else:
            c = gen_cells[tcase]
            val = S[c].subs({t: -G['e1'], s: 1}) if hcase == 0 else S[c].subs({t: 1, s: 0})
            eqs.append(G['z'] * val - 1)
    # relations: basis of three independent parametrised cells
    par = [c for c in K0 if c in T1 or (T2 is not None and c in T2)]
    basis = next(tr for tr in itertools.combinations(par + gen_cells, 3) if rank3(tr))
    M = matrix(QQ, [[1, c[0], c[1]] for c in basis]).transpose()
    for c in K0:
        if c in basis: continue
        lam = M.solve_right(vector(QQ, [1, c[0], c[1]]))
        diff = sum(F(lam[i]) * S[basis[i]] ** 2 for i in range(3)) - S[c] ** 2
        if diff != 0:
            eqs += [diff.coefficient({t: 6 - k, s: k}) for k in range(7)]
    eqs = [x for x in eqs if x != 0]
    return R, eqs, T1, T2, gen_cells, S

if __name__ == '__main__':
    K0 = [tuple(int(v) for v in p.split(',')) for p in sys.argv[1].split(';')]
    print('K0 =', K0)
    tot = []
    for hcase in (0, 1):
        for tcase in range(4):
            R, eqs, T1, T2, gen, S = build(K0, hcase, tcase)
            pass
            t0 = time.time()
            I = R.ideal(eqs)
            # eliminate nothing; t, s do not occur
            if I.is_one():
                tot.append((hcase, tcase, 'UNIT')); print('  case', hcase, tcase, 'UNIT', round(time.time() - t0, 1)); continue
            dim = I.dimension() - 2   # t, s are free
            print('  case', hcase, tcase, 'dim', dim, 'vars', R.ngens(), 'eqs', len(eqs), round(time.time() - t0, 1)); sys.stdout.flush()
            tot.append((hcase, tcase, dim))
    print('T1, T2, generic cells:', sorted(T1), sorted(T2) if T2 else None, gen)
    print('RESULT', tot)
