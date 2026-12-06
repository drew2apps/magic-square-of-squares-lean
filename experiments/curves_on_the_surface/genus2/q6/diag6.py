"""Written by an AI model (g2), not read by a person.
d = 6, the four configurations of shape (0,2)-III whose grid line is the main diagonal G = {(-1,-1),(0,0),(1,1)}
(configs6_g2.json #7, 17, 31, 33); K0 = the six off-diagonal cells, totally even.  Sum-of-two-squares structure:
for the three pairs {(-1,0),(1,0)}, {(0,-1),(0,1)}, {(-1,1),(1,-1)} the forms add up to 2E, so with
P1 = s_{-1,0} + i s_{1,0}, P2 = s_{0,-1} + i s_{0,1}, P3 = s_{-1,1} + i s_{1,-1} (cubic forms) and P' the conjugate
combinations:  F := 2 E o f = P1 P1' = P2 P2' = P3 P3'.  F = 2 l_00 o f = 2 g_{u_00} t_00^2.  By unique factorisation
each P_k = lam_k * (product of the linear forms of a sub-multiset S_k of size 3 of the roots of F), P_k' = kap/lam_k *
(the complement), F = kap * (all).  The remaining relation among the six forms (l_{0,1} - l_{0,-1} = 2(l_{-1,1} -
l_{-1,0})) is  P1^2 + P1'^2 = P2^2 + P2'^2 + P3^2 + P3'^2.  The other two diagonal cells:
l_{-1,-1} = 2E - l_{1,0} - l_{-1,1} + l_{-1,0},  l_{1,1} = 2E - l_{-1,-1}, each must be g_u * (square) with the
configuration's odd set u.  Roots of t_00: homogeneous unknown points (q0 : q1), case split q0 = 1 / (q0, q1) = (0, 1).
Odd points: three normalised to 0, oo, 1 (binary forms t, s, t - s), the others unknown and distinct (Rabinowitsch).
S_k up to complement (P <-> P' is the sign of one square root).  Groebner over F (QQ exact; GF(p) evidence).
usage: diag6.py index [p]"""
import sys, json, itertools, time
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] / 'q1'))
from g2lib import CELLS, allowed_vsets
from sage.all__sagemath_singular import PolynomialRing, QQ, GF
AV = allowed_vsets()
idx = int(sys.argv[1]); F0 = GF(int(sys.argv[2])) if len(sys.argv) > 2 else QQ
vidx = json.load(open(__import__('pathlib').Path(__file__).resolve().parents[1] / 'q1' / 'configs6_g2.json'))[idx][0]
vsets = [AV[k] for k in vidx]; b = len(vsets)
u = {c: [k for k, vs in enumerate(vsets) if c in vs] for c in CELLS}
G = [(-1, -1), (0, 0), (1, 1)]
k00 = len(u[(0, 0)]); dq = (6 - k00) // 2          # number of (double) roots of t_00
def run(qcase):
    names = ['lam1', 'lam2', 'lam3', 'kap'] + ['p%d' % k for k in range(3, b)]
    for j in range(dq): names += ['qa%d' % j, 'qb%d' % j]
    tn = {}
    for c in [(-1, -1), (1, 1)]:
        dt = (6 - len(u[c])) // 2
        tn[c] = ['w%d_%d' % (CELLS.index(c), k) for k in range(dt + 1)]
        names += tn[c]
    names += ['z', 't', 's']
    R = PolynomialRing(F0, names, order='degrevlex'); g = R.gens_dict(); t, s = g['t'], g['s']
    pt = {0: t, 1: s, 2: t - s}
    for k in range(3, b): pt[k] = t - g['p%d' % k] * s
    qforms = []; eq0 = []
    for j in range(dq):
        qa, qb = g['qa%d' % j], g['qb%d' % j]
        if (qcase >> j) & 1: eq0 += [qa, qb - 1]
        else: eq0 += [qa - 1]
        qforms.append(qa * t - qb * s)
    roots = [pt[k] for k in u[(0, 0)]] + [q for q in qforms for _ in range(2)]
    assert len(roots) == 6
    # sub-multisets of size 3 up to complement: index subsets, dedup by (multiset of root identities)
    ident = [('p', k) for k in u[(0, 0)]] + [('q', j) for j in range(dq) for _ in range(2)]
    subs = {}
    for S in itertools.combinations(range(6), 3):
        key = tuple(sorted(ident[i] for i in S)); comp = tuple(sorted(ident[i] for i in range(6) if i not in S))
        k2 = min(key, comp)
        if k2 not in subs: subs[k2] = S
    subs = list(subs.values())
    def prod(ix): 
        r = R(1)
        for i in ix: r *= roots[i]
        return r
    kap = g['kap']; lam = [g['lam1'], g['lam2'], g['lam3']]
    def gu(c):
        r = R(1)
        for k in u[c]: r *= pt[k]
        return r
    def form(lst): 
        dt = len(lst) - 1
        return sum(g[v] * t ** (dt - k) * s ** k for k, v in enumerate(lst))
    prodall = R(1)
    fin = [k for k in range(b) if k >= 3]
    for a, bb in itertools.combinations(range(b), 2):
        A_, B_ = pt[a], pt[bb]
        # distinctness of two points (forms up to scalar): their resultant (determinant)
        ca = (A_.coefficient({t: 1, s: 0}), A_.coefficient({t: 0, s: 1}))
        cb = (B_.coefficient({t: 1, s: 0}), B_.coefficient({t: 0, s: 1}))
        prodall *= (ca[0] * cb[1] - ca[1] * cb[0])
    nunit = 0; surv = []
    for S1, S2, S3 in itertools.product(subs, repeat=3):
        P = []
        for k, S in enumerate((S1, S2, S3)):
            P.append((lam[k] * prod(S), kap * prod([i for i in range(6) if i not in S])))
        # P_k' as kap/lam_k * comp  ->  multiply through: use P' = kap*comp/lam; clear denominators by lam^2
        # identity: sum over k=1 of (P^2 + P'^2) - ... with P' = kap comp / lam:  multiply by lam1^2 lam2^2 lam3^2
        L2 = [lam[0] ** 2, lam[1] ** 2, lam[2] ** 2]
        def sq_sum(k):   # (P_k^2 + P_k'^2) * lam_k^2
            A, Cc = P[k]; return A ** 2 * L2[k] + Cc ** 2      # = lam^2 (lam^2 D^2) ... see below
        # P_k = lam D, P_k' = kap Dc / lam  =>  P^2 + P'^2 = (lam^4 D^2 + kap^2 Dc^2) / lam^2
        D = [prod(S) for S in (S1, S2, S3)]; Dc = [prod([i for i in range(6) if i not in S]) for S in (S1, S2, S3)]
        Q = [lam[k] ** 4 * D[k] ** 2 + kap ** 2 * Dc[k] ** 2 for k in range(3)]
        rel = Q[0] * L2[1] * L2[2] - Q[1] * L2[0] * L2[2] - Q[2] * L2[0] * L2[1]
        eqs = [rel.coefficient({t: 6 - k, s: k}) for k in range(7)]
        # squares: s_{-1,0}^2 = (P1+P1')^2/4, s_{1,0}^2 = -(P1-P1')^2/4, s_{-1,1}^2 = (P3+P3')^2/4; times lam^2
        Fm = kap * prod(range(6))            # F
        # l_{-1,-1} = F - s_{1,0}^2 - s_{-1,1}^2 + s_{-1,0}^2 ; multiply by 4 lam1^2 lam3^2
        P1p = lam[0] ** 2 * D[0] + kap * Dc[0]; P1m = lam[0] ** 2 * D[0] - kap * Dc[0]    # = lam1 (P1 +- P1')
        P3p = lam[2] ** 2 * D[2] + kap * Dc[2]
        lmm = 4 * Fm * L2[0] * L2[2] + P1m ** 2 * L2[2] - P3p ** 2 * L2[0] + P1p ** 2 * L2[2]
        l11 = 2 * Fm * 4 * L2[0] * L2[2] - lmm
        for c, val in (((-1, -1), lmm), ((1, 1), l11)):
            rhs = 4 * L2[0] * L2[2] * gu(c) * form(tn[c]) ** 2
            eqs += [(val - rhs).coefficient({t: 6 - k, s: k}) for k in range(7)]
        eqs += eq0
        eqs.append(g['z'] * lam[0] * lam[1] * lam[2] * kap * prodall - 1)
        I = R.ideal([e for e in eqs if e != 0])
        if I.is_one(): nunit += 1
        else: surv.append(((S1, S2, S3), I.dimension() - 2))
    return nunit, surv, len(subs)

t0 = time.time()
print('config', idx, [sorted(v) for v in vsets], 'u_00 =', u[(0, 0)], 'field', F0); sys.stdout.flush()
for qcase in range(2 ** dq):
    nunit, surv, ns = run(qcase)
    print('  q-case %d: %d sub-multiset classes; %d^3 triples: unit %d, survivors %s' % (qcase, ns, ns, nunit, surv[:10])); sys.stdout.flush()
print('  time', round(time.time() - t0, 1))
