"""Written by an AI model (g2), not read by a person.
Third formulation (used for d >= 4): exact test over Q (Singular via passagemath) that an odd-point configuration has
no rational plane curve of degree d whose image is not a line.
Parametrisation: r <= 3 forces two cells c1 != c2 with u_c1 = u_c2 (pigeonhole: 9 cells, <= 8 affine classes);
then l_c1 o phi = o q1^2, l_c2 o phi = o q2^2 (o = product of the linear forms of the common odd points; constants
absorbed over Qbar), and a third cell c3 (not concurrent with c1, c2; largest |u|) with l_c3 o phi = o_c3 q3^2.
phi = M^{-1} (l_c1 o phi, l_c2 o phi, l_c3 o phi).  For the other six cells: the remainders of the division of
l_c o phi by the linear forms of u_c vanish, and the quotient is a constant times a square (discriminant for degree 2,
the four two-ended conditions for degree 4, none for degree 0).  Odd points: the points of u_c1 first, at t = 0,
infinity, 1, then lam_k.  Torus: leading non-zero coefficient of q1 = 1 (case split).  Rabinowitsch: lam distinct,
not 0, 1.  Rank 3 (image not a line): for every 3x3 minor m of the coefficient matrix of phi a Rabinowitsch w m = 1;
verdict UNIT-AFTER-RANK iff all these ideals are the unit ideal (or UNIT if the ideal without rank condition is).
"""
import sys, json, itertools, time
from sage.all__sagemath_singular import PolynomialRing, QQ, matrix
from g2lib import CELLS, LINE, GRID
from configs import AV
from verify2 import sq_conditions
AUX = '--aux' in sys.argv
if AUX: sys.argv.remove('--aux')
X0MODE = '--x0' in sys.argv
if X0MODE: sys.argv.remove('--x0')

def build(d, vsets, case):
    b = len(vsets)
    u0 = {c: frozenset(k for k, vs in enumerate(vsets) if c in vs) for c in CELLS}
    # pair with equal u: prefer non-empty u (largest)
    pairs = [(c1, c2) for c1, c2 in itertools.combinations(CELLS, 2) if u0[c1] == u0[c2]]
    assert pairs, 'no pair with equal u'
    X0 = [c for c in CELLS if not u0[c]]
    trip = [tr for tr in itertools.combinations(X0, 3) if frozenset(tr) not in GRID] if X0MODE else []
    if trip:
        c1, c2, c3 = trip[0]
    else:
        c1, c2 = max(pairs, key=lambda p: len(u0[p[0]]))
        cands = [c for c in CELLS if c not in (c1, c2) and frozenset([c1, c2, c]) not in GRID]
        c3 = max(cands, key=lambda c: len(u0[c]))
    # relabel points: those of u_c1 first, then those of u_c3, then the rest
    first = sorted(u0[c1]) + sorted(u0[c3] - u0[c1])
    order = first + [k for k in range(b) if k not in first]
    perm = {old: new for new, old in enumerate(order)}
    u = {c: sorted(perm[k] for k in u0[c]) for c in CELLS}
    m1 = (d - len(u[c1])) // 2; m3 = (d - len(u[c3])) // 2
    names = ['lam%d' % k for k in range(3, b)] + ['z', 'w']
    names += ['p%d' % i for i in range(m1 + 1)] + ['q%d' % i for i in range(m1 + 1)] + ['r%d' % i for i in range(m3 + 1)]
    aux = [c for c in CELLS if c not in (c1, c2, c3) and d - len(u[c]) == 4] if AUX else []
    for c in aux: names += ['x%d%d_%d' % (c[0] + 1, c[1] + 1, i) for i in range(3)]
    names += ['s', 't']
    R = PolynomialRing(QQ, names, order='degrevlex')
    G = R.gens_dict(); s, t = G['s'], G['t']
    lams = [G['lam%d' % k] for k in range(3, b)]
    Lp = [t, s, t - s] + [t - l * s for l in lams]
    def o(cl):
        p = R(1)
        for k in cl: p *= Lp[k]
        return p
    def form(prefix, m):
        return sum(G['%s%d' % (prefix, i)] * s ** (m - i) * t ** i for i in range(m + 1))
    A = [o(u[c1]) * form('p', m1) ** 2, o(u[c2]) * form('q', m1) ** 2, o(u[c3]) * form('r', m3) ** 2]
    Mb = matrix(QQ, [LINE[c] for c in (c1, c2, c3)]); Mi = Mb.inverse()
    phi = [sum(Mi[i, k] * A[k] for k in range(3)) for i in range(3)]
    def coeffs(F):
        return [F.coefficient({s: d - j, t: j}) for j in range(d + 1)]
    def divide(cf, k):
        m = len(cf) - 1
        if k == 0: return cf[1:], cf[0]
        if k == 1: return cf[:m], cf[m]
        mu = R(1) if k == 2 else lams[k - 3]
        top = list(reversed(cf)); qd = [top[0]]
        for j in range(1, m): qd.append(top[j] + mu * qd[-1])
        return list(reversed(qd)), top[m] + mu * qd[-1]
    eqs = []
    for c in CELLS:
        if c in (c1, c2, c3): continue
        f = coeffs(sum(LINE[c][i] * phi[i] for i in range(3)))
        for k in u[c]:
            f, rem = divide(f, k)
            eqs.append(rem)
        if c in aux:
            xs = [G['x%d%d_%d' % (c[0] + 1, c[1] + 1, i)] for i in range(3)]
            sq = [xs[0]**2, 2*xs[0]*xs[1], xs[1]**2 + 2*xs[0]*xs[2], 2*xs[1]*xs[2], xs[2]**2]
            eqs += [f[k] - sq[k] for k in range(5)]
        else:
            eqs += sq_conditions(f)
    nd = R(1)
    for l in lams: nd *= l * (l - 1)
    for l1, l2 in itertools.combinations(lams, 2): nd *= (l1 - l2)
    eqs.append(G['z'] * nd - 1)
    pv = [G['p%d' % i] for i in range(m1 + 1)]
    eqs += pv[:case] + [pv[case] - 1, s, t]
    M = matrix(R, [coeffs(phi[i]) for i in range(3)])
    # (p : q) non-constant, else Gamma lies on a line through L_c1 cap L_c2: 2x2 minors of the coefficient matrix
    PQ = matrix(R, [[G['p%d' % i] for i in range(m1 + 1)], [G['q%d' % i] for i in range(m1 + 1)]])
    pqminors = [PQ.matrix_from_columns(list(cc)).det() for cc in itertools.combinations(range(m1 + 1), 2)]
    return R, eqs, M, m1 + 1, (c1, c2, c3), pqminors

def run(d, vsets, tlimit=None):
    verdicts = []
    case = 0
    while True:
        R, eqs, M, ncases, basis, pqm = build(d, vsets, case)
        w = R.gens_dict()['w']
        if all(R.ideal(eqs + [w * mm - 1]).is_one() for mm in pqm):
            verdicts.append('UNIT-PQ')     # every solution has (p : q) constant, i.e. image in a line
            case += 1
            if case >= ncases: break
            continue
        I = R.ideal(eqs)
        if I.is_one():
            verdicts.append('UNIT')
        else:
            bad = None
            w = R.gens_dict()['w']
            for cols in itertools.combinations(range(d + 1), 3):
                mnr = M.matrix_from_columns(list(cols)).det()
                J = R.ideal(eqs + [w * mnr - 1])
                if not J.is_one():
                    bad = 'NONUNIT(minor %s, dim %d)' % (cols, J.dimension()); break
            verdicts.append(bad or 'UNIT-AFTER-RANK')
        case += 1
        if case >= ncases: break
    return verdicts, basis

if __name__ == '__main__':
    d = int(sys.argv[1]); fn = sys.argv[2]
    data = json.load(open(fn))
    sel = range(len(data)) if len(sys.argv) < 4 else [int(x) for x in sys.argv[3].split(',')]
    print('Written by an AI model (g2), not read by a person. verify3.py d=%d %s' % (d, fn)); sys.stdout.flush()
    for k in sel:
        key, inv = data[k]
        vsets = [AV[i] for i in key]
        t0 = time.time()
        v, basis = run(d, vsets)
        print('config %d (b, r, g) = %s: %s  [%.1f s] basis %s %s' % (k, inv, v, time.time() - t0, basis,
              [sorted(vs) for vs in vsets])); sys.stdout.flush()
