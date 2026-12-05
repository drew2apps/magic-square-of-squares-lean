"""Written by an AI model (g2), not read by a person.
Exact test of one odd-point configuration (configs.py) for a rational plane curve of degree d, over Q (Singular via
passagemath).  Unknowns: the odd points at t = 0, infinity, 1, lam_3, ..., lam_{b-1} (homogeneous (s:t)); for every
cell c a binary form q_c of degree (d - |u_c|)/2; three non-concurrent cells c1, c2, c3 determine phi = (E, al, be)
by  l_{c_k} o phi = o_{c_k} q_{c_k}^2  (o_c = product of the linear forms of the odd points of c); the other six
cells give the equations  l_c o phi - o_c q_c^2 = 0  (all coefficients).  Over Qbar every constant is a square, so
l_c o phi = kappa o_c q^2 is no restriction.  Torus: q_c -> nu q_c for all c (phi -> nu^2 phi): normalised by the
first non-zero coefficient of q_{c1} (case split).  Non-degeneracy: Rabinowitsch in prod lam (lam-1) (lam_i-lam_j).
Verdict UNIT: no solution at all; else the ideal is saturated by each 3x3 minor of the coefficient matrix of
(A1, A2, A3) = (l_{c_k} o phi) (rank 3 = image not a line); UNIT-AFTER-RANK if every saturation is the unit ideal
(every solution has image in a line); otherwise NONUNIT (inspect).
"""
import sys, json, itertools, time
from sage.all__sagemath_singular import PolynomialRing, QQ, matrix
from g2lib import CELLS, LINE, GRID
from configs import AV

def concurrent(c1, c2, c3):
    return frozenset([c1, c2, c3]) in GRID

def build(d, vsets, case):
    b = len(vsets)
    u = {c: [k for k, vs in enumerate(vsets) if c in vs] for c in CELLS}
    # choose three non-concurrent cells, prefer large |u| (fewer unknowns)
    order = sorted(CELLS, key=lambda c: -len(u[c]))
    for c1, c2, c3 in itertools.combinations(order, 3):
        if not concurrent(c1, c2, c3): break
    basis = [c1, c2, c3]
    names = ['z'] + ['lam%d' % k for k in range(3, b)]
    qn = {}
    for c in CELLS:
        m = (d - len(u[c])) // 2
        qn[c] = ['q%d%d_%d' % (c[0] + 1, c[1] + 1, i) for i in range(m + 1)]
        names += qn[c]
    R = PolynomialRing(QQ, names + ['s', 't'], order='degrevlex')
    G = dict(zip(names + ['s', 't'], R.gens()))
    s, t = G['s'], G['t']
    lams = [G['lam%d' % k] for k in range(3, b)]
    Lp = [t, s, t - s] + [t - l * s for l in lams]
    def o(c):
        p = R(1)
        for k in u[c]: p *= Lp[k]
        return p
    def q(c):
        m = len(qn[c]) - 1
        return sum(G[qn[c][i]] * s ** (m - i) * t ** i for i in range(m + 1))
    A = [o(c) * q(c) ** 2 for c in basis]
    Mb = matrix(QQ, [LINE[c] for c in basis])          # rows: coefficients of l_c in (E, al, be)
    Minv = Mb.inverse()
    phi = [sum(Minv[i, k] * A[k] for k in range(3)) for i in range(3)]   # (E, al, be)
    coeq = []
    for c in CELLS:
        if c in basis: continue
        F = sum(LINE[c][i] * phi[i] for i in range(3)) - o(c) * q(c) ** 2
        for j in range(d + 1):
            cf = F.coefficient({s: d - j, t: j})
            if cf != 0: coeq.append(cf)
    z = G['z']
    nd = R(1)
    for l in lams: nd *= l * (l - 1)
    for l1, l2 in itertools.combinations(lams, 2): nd *= (l1 - l2)
    coeq.append(z * nd - 1)
    q1 = [G[n] for n in qn[c1]]
    for i in range(case):
        coeq.append(q1[i])
    coeq.append(q1[case] - 1)
    coeq += [s, t]          # s, t do not occur in the coefficient equations: kill them
    Acoef = [[Ak.coefficient({s: d - j, t: j}) for j in range(d + 1)] for Ak in A]
    P = R
    return P, coeq, Acoef, basis, len(q1)

def run(d, vsets, verbose=False):
    out = []
    ncase = None
    case = 0
    verdicts = []
    while True:
        P, eqs, Acoef, basis, nq1 = build(d, vsets, case)
        I = P.ideal(eqs)
        GB = I.groebner_basis()
        if list(GB) == [1]:
            verdicts.append('UNIT')
        else:
            M = matrix(P, Acoef)
            allunit = True
            for cols in itertools.combinations(range(d + 1), 3):
                mnr = M.matrix_from_columns(list(cols)).det()
                if mnr == 0: continue
                J = I.saturation(P.ideal([mnr]))[0]
                if not J.is_one():
                    allunit = False
                    verdicts.append('NONUNIT(minor %s, dim %d)' % (cols, J.dimension()))
                    break
            if allunit: verdicts.append('UNIT-AFTER-RANK')
        case += 1
        if case >= nq1: break
    return verdicts

if __name__ == '__main__':
    d = int(sys.argv[1]); fn = sys.argv[2]
    data = json.load(open(fn))
    sel = range(len(data)) if len(sys.argv) < 4 else [int(x) for x in sys.argv[3].split(',')]
    print('Written by an AI model (g2), not read by a person. verify.py d=%d %s' % (d, fn)); sys.stdout.flush()
    for k in sel:
        key, inv = data[k]
        vsets = [AV[i] for i in key]
        t0 = time.time()
        v = run(d, vsets)
        print('config %d (b, r, g) = %s: %s  [%.1f s]  %s' % (k, inv, v, time.time() - t0,
              [sorted(vs) for vs in vsets])); sys.stdout.flush()
