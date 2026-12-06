"""Written by an AI model (g2), not read by a person.
d = 6, shape (0,2)-III with G = main diagonal (configs6_g2.json #7, 17, 31, 33).  K0 = the six off-diagonal cells,
totally even.  Structure used (each step a divisibility in C[t, s]):
 * G: l_{-1,-1} + l_{1,1} = 2 l_00.  #31, #33 (pair = the two outer cells, odd set A; b = (0,0)):
   l_{-1,-1} o f = g_A t1^2, l_{11} o f = g_A t2^2, F := 2 l_00 o f = g_A (t1^2 + t2^2) = kap g_{B'} Q^2; the point
   of A - B' divides Q, and t1 + i t2, t1 - i t2 are complementary products of the linear forms of the remaining
   points (enumerated).  #7, #17 (pair = (0,0), (1,1), odd set A; b = (-1,-1)): l_00 o f = g_A t0^2,
   l_11 o f = g_A t1^2, l_{-1,-1} o f = g_{B'} tb^2, the point of A - B' divides tb, and sqrt2 t0 -+ t1 are
   complementary products (enumerated); t0's roots are unknowns (q1, q2) where needed.
 * K0: F = 2E o f = P_k P_k' (k = 1, 2, 3) for P1 = s_{-1,0} + i s_{1,0}, P2 = s_{0,-1} + i s_{0,1},
   P3 = s_{-1,1} + i s_{1,-1}; each P_k = lam_k D(S_k), P_k' = mu_k D(S_k^c) for a sub-multiset S_k of size 3 of the
   roots of F (enumerated, up to complement), lam_k mu_k = (leading constant of F); plus
   P1^2 + P1'^2 = P2^2 + P2'^2 + P3^2 + P3'^2   and   l_{-1,-1} = 2E - l_{1,0} - l_{-1,1} + l_{-1,0}, i.e.
   4 l_{-1,-1} o f = 4F + (P1 + P1')^2 + (P1 - P1')^2 - (P3 + P3')^2.
 Odd points: p0 = 1, the point of A - B' = 0 (t), the point odd for all three cells = oo (s); others unknown,
 distinct (Rabinowitsch).  Groebner over QQ (EXACT) or GF(p).  usage: diag6b.py index [p]"""
import sys, json, itertools, time
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] / 'q1'))
from g2lib import CELLS, allowed_vsets
from sage.all__sagemath_singular import PolynomialRing, QQ, GF, QuadraticField
AV = allowed_vsets()
import os
CTRL = int(os.environ.get('CTRL', '0'))   # 1: drop R3 and the G-cell identity (positive control: must be non-unit); 2: drop the G-cell identity only
idx = int(sys.argv[1]); P0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0
vidx = json.load(open(__import__('pathlib').Path(__file__).resolve().parents[1] / 'q1' / 'configs6_g2.json'))[idx][0]
vsets = [AV[k] for k in vidx]; b = len(vsets)
u = {c: frozenset(k for k, vs in enumerate(vsets) if c in vs) for c in CELLS}
outer_pair = (u[(-1, -1)] == u[(1, 1)])          # #31, #33
pair = [(-1, -1), (1, 1)] if outer_pair else [(0, 0), (1, 1)]
single = (0, 0) if outer_pair else (-1, -1)
A = u[pair[0]]; Bp = u[single]
(pAB,) = tuple(A - Bp)                            # the point of A - B' (one point: y = 1 in all four)
(pall,) = tuple(k for k in range(b) if len(vsets[k]) == 3) if sum(1 for v in vsets if len(v) == 3) == 1 else (None,)
allp = [k for k in range(b) if len(vsets[k]) == 3]
pinf = allp[0]
others = [k for k in range(b) if k not in (pAB, pinf)]
p1 = others[0]
# field: need i and sqrt(2): work over QQ with variables I2 (I2^2 = -1) and R2 (R2^2 = 2) adjoined as equations
def build(split, subsets, q_needed):
    names = ['I2', 'R2', 'kap', 'lam', 'mu'] + ['l1', 'l2', 'l3', 'm1', 'm2', 'm3']
    names += ['p%d' % k for k in others[1:]]
    names += ['q%d' % j for j in range(q_needed)]
    names += ['z', 't', 's']
    F0 = GF(P0) if P0 else QQ
    R = PolynomialRing(F0, names, order='degrevlex'); g = R.gens_dict(); t, s = g['t'], g['s']
    I2, R2 = g['I2'], g['R2']
    L = {pAB: t, pinf: s, p1: t - s}
    for k in others[1:]: L[k] = t - g['p%d' % k] * s
    eqs = [I2 ** 2 + 1, R2 ** 2 - 2]
    return R, g, L, eqs

def gu(L, S):
    r = 1
    for k in S: r = r * L[k]
    return r

def run():
    t0 = time.time()
    # the G-part: the points other than A - B' that enter the product
    if outer_pair:
        # F = g_A (t1^2 + t2^2) = kap g_B' Q^2, Q = c L[pAB]  =>  t1^2 + t2^2 = kap' * g_{B' - A} * L[pAB] (degree 6 - |A|)
        rest = sorted(Bp - A) + [pAB]
    else:
        # g_B' tb^2 = g_A (2 t0^2 - t1^2), tb = c L[pAB] => 2 t0^2 - t1^2 = kap' g_{B' - A} L[pAB]
        rest = sorted(Bp - A) + [pAB]
    nrest = len(rest); half = nrest // 2
    splits = [S for S in itertools.combinations(rest, half)]
    total = 0; unit = 0; surv = []
    for split in splits:
        comp = [k for k in rest if k not in split]
        q_needed = 0 if outer_pair else (2 if len(A) == 2 else 1)
        R, g, L, eqs0 = build(split, None, q_needed)
        t, s = g['t'], g['s']; I2, R2 = g['I2'], g['R2']
        lam, mu, kap = g['lam'], g['mu'], g['kap']
        X = lam * gu(L, split); Y = mu * gu(L, comp)       # X * Y = kap' * prod(rest)
        if outer_pair:
            t1 = (X + Y) / 2; t2 = (X - Y) / (2 * I2) if False else None
            # t1 + i t2 = X, t1 - i t2 = Y  =>  t1 = (X+Y)/2, t2 = (X - Y)/(2i) = -i (X - Y)/2
            h2 = R.base_ring()(1) / R.base_ring()(2); t1 = (X + Y) * h2; t2 = -I2 * (X - Y) * h2
            lmm = gu(L, A) * t1 ** 2                 # l_{-1,-1} o f
            F = gu(L, A) * (t1 ** 2 + t2 ** 2)       # = 2 l_00 o f
            roots = [L[k] for k in sorted(Bp)] + [L[pAB], L[pAB]]
            lead_eq = []
        else:
            # sqrt2 t0 - t1 = X, sqrt2 t0 + t1 = Y
            t0f = (X + Y) * R2 * (R.base_ring()(1) / R.base_ring()(4))
            t1f = (Y - X) * (R.base_ring()(1) / R.base_ring()(2))
            F = 2 * gu(L, A) * t0f ** 2
            lmm = 2 * gu(L, A) * t0f ** 2 * 2 - gu(L, A) * t1f ** 2   # l_{-1,-1} = 2 l_00 - l_11
            lmm = 2 * (gu(L, A) * t0f ** 2) - gu(L, A) * t1f ** 2
            # roots of t0: unknowns q (t0 = c (t - q1 s)(t - q2 s) or c (t - q1 s))
            qs = [(s if (QCASE >> j) & 1 else t - g['q%d' % j] * s) for j in range(q_needed)]
            lead_eq0 = [g['q%d' % j] for j in range(q_needed) if (QCASE >> j) & 1]
            prodq = 1
            for qq in qs: prodq = prodq * qq
            # t0f must equal const * prodq: impose t0f * coeff = ... via kap: t0f = kap * prodq
            lead_eq = lead_eq0 + [(t0f - kap * prodq).coefficient({t: len(qs) - k, s: k}) for k in range(len(qs) + 1)]
            roots = [L[k] for k in sorted(A)] + [qq for qq in qs for _ in range(2)]
        assert len(roots) == 6
        Fl = None
        ident = list(range(6))
        # sub-multisets of size 3 up to complement (roots given as forms; equal forms = same root)
        keyof = lambda S: tuple(sorted(str(roots[i]) for i in S))
        subs = {}
        for S in itertools.combinations(range(6), 3):
            k1 = keyof(S); k2 = keyof([i for i in range(6) if i not in S])
            kk = min(k1, k2)
            if kk not in subs: subs[kk] = S
        subs = list(subs.values())
        def D(ix):
            r = R(1)
            for i in ix: r *= roots[i]
            return r
        Dall = D(range(6))
        # F = cF * Dall: cF from comparing a coefficient -- impose F = cF Dall with cF = l_k m_k
        for S1, S2, S3 in itertools.product(subs, repeat=3):
            total += 1
            eqs = list(eqs0) + list(lead_eq)
            lk = [g['l1'], g['l2'], g['l3']]; mk = [g['m1'], g['m2'], g['m3']]
            P = []; Pp = []
            for k, S in enumerate((S1, S2, S3)):
                P.append(lk[k] * D(S)); Pp.append(mk[k] * D([i for i in range(6) if i not in S]))
            for k in range(3):
                eqs += [(P[k] * Pp[k] - F).coefficient({t: 6 - j, s: j}) for j in range(7)]
            rel = P[0] ** 2 + Pp[0] ** 2 - P[1] ** 2 - Pp[1] ** 2 - P[2] ** 2 - Pp[2] ** 2
            if CTRL != 1: eqs += [rel.coefficient({t: 6 - j, s: j}) for j in range(7)]
            gcell = 4 * lmm - (4 * F + (P[0] + Pp[0]) ** 2 + (P[0] - Pp[0]) ** 2 - (P[2] + Pp[2]) ** 2)
            if CTRL == 0: eqs += [gcell.coefficient({t: 6 - j, s: j}) for j in range(7)]
            # non-degeneracy: odd points distinct (and != 0, 1, oo), lam, mu != 0
            dist = R(1)
            fin = [g['p%d' % k] for k in others[1:]]
            for x in fin: dist *= x * (x - 1)
            for x, y in itertools.combinations(fin, 2): dist *= (x - y)
            eqs.append(g['z'] * dist * lam * mu - 1)
            I = R.ideal([e for e in eqs if e != 0])
            if I.is_one(): unit += 1
            else: surv.append((split, (S1, S2, S3), I.dimension() - 2))
    return total, unit, surv, time.time() - t0

nq = 0 if outer_pair else (2 if len(A) == 2 else 1)
for QCASE in range(2 ** nq):
    total, unit, surv, dt = run()
    print('q-case', QCASE, end=': ')
    print('config %d (%s pair %s, single %s): %d systems, unit %d, survivors %d %s   [%s, %.1f s]' % (
    idx, 'outer' if outer_pair else 'middle', pair, single, total, unit, len(surv), surv[:6],
        'GF(%d)' % P0 if P0 else 'QQ', dt)); sys.stdout.flush()
