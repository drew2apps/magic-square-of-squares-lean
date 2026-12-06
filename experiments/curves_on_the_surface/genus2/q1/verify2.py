"""Written by an AI model (g2), not read by a person.
Second formulation (independent of verify.py's q-unknowns; as G1C's gen_magma_compact.py) of the test of one
odd-point configuration for a rational plane curve of degree d <= 5 over Q, in Singular (passagemath).
Unknowns: phi = (E, al, be) (binary forms of degree d: 3(d+1) coefficients), lam_3..lam_{b-1}, z (Rabinowitsch).
Odd points t_P = 0, infinity, 1, lam_3, ...  Conditions:
  (i)  l_c(phi(t_P)) = 0 for every P in u_c (linear in phi);
  (ii) the quotient f_c = (l_c o phi) / o_c (synthetic division, exact by (i)) is a constant times a square:
       degree 0: nothing; 2: discriminant; 4: the four conditions read from both ends (complete: see G1C);
  (iii) scaling: phi(t_{P0}) = S (the special point) at the first odd point P0 with |v_P0| >= 2 (phi(t_P0) != 0, else
       base point), or, if there is none, phi(t_P0) = A + mu B on L_c (and the case phi(t_P0) = B), A, B on L_c;
  (iv) z * prod lam (lam - 1) (lam_i - lam_j) = 1.
Verdict UNIT, or the ideal saturated by every 3x3 minor of the 3 x (d+1) coefficient matrix of phi (image not a line):
UNIT-AFTER-RANK if all are the unit ideal, else NONUNIT."""
import sys, json, itertools, time
QUARTIC_AUX = True
from sage.all__sagemath_singular import PolynomialRing, QQ, matrix
from g2lib import CELLS, LINE, SPECIAL
from configs import AV

def special_point(vs):
    for P, s in SPECIAL.items():
        if vs <= s: return [QQ(x) for x in P]

def sq_conditions(g):
    m = len(g) - 1
    if m == 0: return []
    if m == 2: return [g[1] ** 2 - 4 * g[0] * g[2]]
    if m == 4:
        g0, g1, g2, g3, g4 = g
        return [g1 * (4 * g0 * g2 - g1 ** 2) - 8 * g0 ** 2 * g3, (4 * g0 * g2 - g1 ** 2) ** 2 - 64 * g0 ** 3 * g4,
                g3 * (4 * g4 * g2 - g3 ** 2) - 8 * g4 ** 2 * g1, (4 * g4 * g2 - g3 ** 2) ** 2 - 64 * g4 ** 3 * g0]
    raise ValueError('degree %d quotient not implemented' % m)

def build(d, vsets, case):
    vsets = sorted(vsets, key=lambda vs: -len(vs))
    b = len(vsets)
    u = {c: [k for k, vs in enumerate(vsets) if c in vs] for c in CELLS}
    names = ['e%d' % k for k in range(d + 1)] + ['a%d' % k for k in range(d + 1)] + ['b%d' % k for k in range(d + 1)]
    names += ['lam%d' % k for k in range(3, b)] + ['z', 'mu']
    if QUARTIC_AUX:
        for c in CELLS:
            if d - len(u[c]) == 4: names += ['x%d%d_%d' % (c[0] + 1, c[1] + 1, i) for i in range(3)]
    R = PolynomialRing(QQ, names, order='degrevlex')
    G = R.gens_dict()
    co = [[G['%s%d' % (x, k)] for k in range(d + 1)] for x in 'eab']   # co[i][k]: coefficient of s^(d-k) t^k
    lams = [G['lam%d' % k] for k in range(3, b)]
    # point k: t-value (s:t) = (1:0) for k=0 (t=0), (0:1) for k=1 (infinity), (1:1), (1:lam)
    def evalpt(cf, k):
        m = len(cf) - 1
        if k == 0: return cf[0]
        if k == 1: return cf[m]
        mu = R(1) if k == 2 else lams[k - 3]
        return sum(cf[j] * mu ** j for j in range(m + 1))
    def syndiv(cf, k):
        """divide sum cf[j] s^(m-j) t^j by the linear form vanishing at point k; return quotient coeffs, remainder"""
        m = len(cf) - 1
        if k == 0: return cf[:m], cf[0] if False else cf[0]   # placeholder, replaced below
    eqs = []
    def divide(cf, k):
        m = len(cf) - 1
        if k == 0:      # t = 0: form vanishes iff coefficient of s^m (j=0) is 0; quotient by t
            return cf[1:], cf[0]
        if k == 1:      # s = 0 (infinity): coefficient of t^m; quotient by s
            return cf[:m], cf[m]
        mu = R(1) if k == 2 else lams[k - 3]
        # divide by (t - mu s): F(s,t) = (t - mu s) Q + r s^m ; in t with s = 1: synthetic division at t = mu
        # coefficients in increasing powers of t: cf[0..m]; Horner from the top
        top = list(reversed(cf))           # cf[m], cf[m-1], ..., cf[0]  (descending powers of t)
        qd = [top[0]]
        for j in range(1, m):
            qd.append(top[j] + mu * qd[-1])
        r = top[m] + mu * qd[-1]
        return list(reversed(qd)), r
    for c in CELLS:
        f = [sum(LINE[c][i] * co[i][k] for i in range(3)) for k in range(d + 1)]
        for k in u[c]:
            f, r = divide(f, k)
            eqs.append(r)
        if len(f) - 1 == 4 and QUARTIC_AUX:
            xs = [G['x%d%d_%d' % (c[0] + 1, c[1] + 1, i)] for i in range(3)]
            sq = [xs[0]**2, 2*xs[0]*xs[1], xs[1]**2 + 2*xs[0]*xs[2], 2*xs[1]*xs[2], xs[2]**2]
            eqs += [f[k] - sq[k] for k in range(5)]
        else:
            eqs += sq_conditions(f)
    # scaling
    P0 = next((k for k, vs in enumerate(vsets) if len(vs) >= 2), None)
    if P0 is not None:
        S = special_point(vsets[P0])
        v = [evalpt(co[i], P0) for i in range(3)]
        eqs += [v[i] - S[i] for i in range(3)]
        ncases = 1
    else:
        P0 = 0
        c = next(iter(vsets[0]))
        # two points on L_c: kernel of (1, i, j)
        ker = matrix(QQ, [list(LINE[c])]).right_kernel().basis()
        A, B = [list(x) for x in ker]
        v = [evalpt(co[i], P0) for i in range(3)]
        if case == 0: eqs += [v[i] - A[i] - G['mu'] * B[i] for i in range(3)]
        else: eqs += [v[i] - B[i] for i in range(3)]
        ncases = 2
    nd = R(1)
    for l in lams: nd *= l * (l - 1)
    for l1, l2 in itertools.combinations(lams, 2): nd *= (l1 - l2)
    eqs.append(G['z'] * nd - 1)
    if P0 is not None and ncases == 1: eqs.append(G['mu'])
    M = matrix(R, [[co[i][k] for k in range(d + 1)] for i in range(3)])
    return R, eqs, M, ncases

def run(d, vsets):
    verdicts = []
    case = 0
    while True:
        R, eqs, M, ncases = build(d, vsets, case)
        I = R.ideal(eqs)
        if I.is_one():
            verdicts.append('UNIT')
        else:
            bad = None
            for cols in itertools.combinations(range(d + 1), 3):
                mnr = M.matrix_from_columns(list(cols)).det()
                J = I.saturation(R.ideal([mnr]))[0]
                if not J.is_one():
                    bad = 'NONUNIT(minor %s, dim %d)' % (cols, J.dimension()); break
            verdicts.append(bad or 'UNIT-AFTER-RANK')
        case += 1
        if case >= ncases: break
    return verdicts

if __name__ == '__main__':
    d = int(sys.argv[1]); fn = sys.argv[2]
    data = json.load(open(fn))
    sel = range(len(data)) if len(sys.argv) < 4 else [int(x) for x in sys.argv[3].split(',')]
    print('Written by an AI model (g2), not read by a person. verify2.py d=%d %s' % (d, fn)); sys.stdout.flush()
    for k in sel:
        key, inv = data[k]
        vsets = [AV[i] for i in key]
        t0 = time.time()
        v = run(d, vsets)
        print('config %d (b, r, g) = %s: %s  [%.1f s]  %s' % (k, inv, v, time.time() - t0,
              [sorted(vs) for vs in vsets])); sys.stdout.flush()
