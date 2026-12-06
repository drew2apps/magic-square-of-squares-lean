"""Written by an AI model (g2), not read by a person.
d = 8, any genus-2 configuration of configs2n_d8_g2.json (h = 0): centre-star factorisation with the full odd
structure.  Forms: l_c o f = g_{u_c} t_c^2 (t_c of degree (8 - |u_c|)/2; for c in K0, u_c empty).
Centre: F := 2 l_00 o f = 2 g_{u_00} t_00^2; the roots of t_00 are unknown homogeneous points (r_i : 1) or oo
(case split on how many are at oo); the three first odd points are normalised to 0 (t), oo (s), 1 (t - s), the
others are unknown finite and distinct; t_00 = product of its root forms (projective scaling).
Antipodal pairs {c, -c} with u_c = u_-c (= u): l_c + l_-c = 2 l_00 gives (t_c + i t_-c)(t_c - i t_-c) = F / g_u,
so t_c +- i t_-c = lam D(S), mu D(S^c) for a sub-multiset S of the roots of F / g_u (enumerated up to complement),
lam mu = the leading constant.  Other cells: generic t_c.  Then a complement of the factorised antipodal relations
in the 6-dimensional relation space is imposed on the forms.  Survivors in which two antipodal pairs with the same
u use the same root set (up to complement) are composite maps (the four forms span W): reported separately.
Groebner over QQ (exact) or GF(p).  usage: star8g.py index [p]"""
import sys, json, itertools, time
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] / 'q1'))
from g2lib import CELLS, GRID, allowed_vsets
from sage.all__sagemath_singular import PolynomialRing, QQ, GF, matrix
AV = allowed_vsets()
idx = int(sys.argv[1]); P0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0
F0 = GF(P0) if P0 else QQ
d = 8
vidx = json.load(open(__import__('pathlib').Path(__file__).resolve().parents[1] / 'q1' / 'configs2n_d8_g2.json'))[idx][0]
vsets = [AV[k] for k in vidx]; b = len(vsets)
u = {c: tuple(k for k, vs in enumerate(vsets) if c in vs) for c in CELLS}
ctr = (0, 0)
pairs = []
for c in CELLS:
    cc = (-c[0], -c[1])
    if c < cc and c != ctr and u[c] == u[cc] and set(u[c]) <= set(u[ctr]):
        pairs.append((c, cc))
# relation space: 8 grid-line relations, rank 6
def gridrel(T):
    for m in T:
        o = [c for c in T if c != m]
        if (o[0][0] + o[1][0], o[0][1] + o[1][1]) == (2 * m[0], 2 * m[1]): return {o[0]: 1, o[1]: 1, m: -2}
allrels = [gridrel(T) for T in GRID]
def rk(vs): return matrix(QQ, [[v.get(c, 0) for c in CELLS] for v in vs]).rank() if vs else 0
import os
MAXP = int(os.environ.get('MAXPAIRS', '9'))
pairs = pairs[:MAXP]          # factorise at most MAXP antipodal pairs; the others become generic cells
used = [{c: 1, cc: 1, ctr: -2} for c, cc in pairs]
extra = []
for v in allrels:
    if rk(used + extra + [v]) > rk(used + extra): extra.append(v)
assert rk(used + extra) == 6
nq = (d - len(u[ctr])) // 2
def run(ninf):
    names = ['I2', 'z'] + ['p%d' % k for k in range(3, b)] + ['r%d' % j for j in range(nq)]
    names += ['l%d' % k for k in range(len(pairs))] + ['m%d' % k for k in range(len(pairs))]
    gen = [c for c in CELLS if c != ctr and not any(c in pr for pr in pairs)]
    for c in gen:
        names += ['g%d_%d' % (CELLS.index(c), k) for k in range((d - len(u[c])) // 2 + 1)]
    names += ['t', 's']
    R = PolynomialRing(F0, names, order='degrevlex'); G = R.gens_dict(); t, s = G['t'], G['s']; I2 = G['I2']
    pt = {0: t, 1: s, 2: t - s}
    for k in range(3, b): pt[k] = t - G['p%d' % k] * s
    rootf = [s if j < ninf else t - G['r%d' % j] * s for j in range(nq)]
    base = [I2 ** 2 + 1] + [G['r%d' % j] for j in range(ninf)]
    def gu(S):
        r = R(1)
        for k in S: r *= pt[k]
        return r
    t00 = R(1)
    for f in rootf: t00 *= f
    Fm = 2 * gu(u[ctr]) * t00 ** 2
    # labels of the roots of F: odd points of u_00 (simple) and the r_j (double)
    labF = [('p', k) for k in u[ctr]] + [('r', j) for j in range(nq) for _ in range(2)]
    form = {('p', k): pt[k] for k in range(b)}
    for j in range(nq): form[('r', j)] = rootf[j]
    dist = R(1)
    fin = [G['p%d' % k] for k in range(3, b)]
    for x in fin: dist *= x * (x - 1)
    for x, y in itertools.combinations(fin, 2): dist *= (x - y)
    base.append(G['z'] * dist - 1)
    pair_subs = []
    for c, cc in pairs:
        lab = list(labF)
        for k in u[c]: lab.remove(('p', k))     # F / g_u
        subs = {}
        for S in itertools.combinations(range(len(lab)), len(lab) // 2):
            k1 = tuple(sorted(lab[i] for i in S)); k2 = list(lab)
            for i in S: k2.remove(lab[i])
            k2 = tuple(sorted(k2)); kk = min(k1, k2)
            if kk not in subs: subs[kk] = (k1, k2)
        pair_subs.append((lab, list(subs.values())))
    def prodf(labels):
        r = R(1)
        for L in labels: r *= form[L]
        return r
    gens_t = {}
    for c in gen:
        gens_t[c] = sum(G['g%d_%d' % (CELLS.index(c), k)] * t ** ((d - len(u[c])) // 2 - k) * s ** k
                        for k in range((d - len(u[c])) // 2 + 1))
    nunit = 0; surv = []; comp = 0
    for choice in itertools.product(*[ps[1] for ps in pair_subs]):
        eqs = list(base)
        val = {ctr: Fm / 2 if False else gu(u[ctr]) * t00 ** 2}
        for k, ((c, cc), (S, Sc)) in enumerate(zip(pairs, choice)):
            lam, mu = G['l%d' % k], G['m%d' % k]
            P = lam * prodf(S); Pp = mu * prodf(Sc)
            # P P' = F / g_u  <=>  lam mu prodf(all) = 2 t00^2 g_{u00} / g_u ; leading constant: lam mu = 2
            eqs.append(lam * mu - 2)
            q = F0(1) / F0(4)
            val[c] = gu(u[c]) * (P + Pp) ** 2 * q
            val[cc] = -gu(u[c]) * (P - Pp) ** 2 * q
        for c in gen: val[c] = gu(u[c]) * gens_t[c] ** 2
        for v in extra:
            e = sum(F0(coef) * val[c] for c, coef in v.items())
            eqs += [e.coefficient({t: d - j, s: j}) for j in range(d + 1)]
        I = R.ideal([x for x in eqs if x != 0])
        if I.is_one(): nunit += 1
        else:
            same = any(choice[i] == choice[j] and u[pairs[i][0]] == u[pairs[j][0]] for i in range(len(pairs)) for j in range(i))
            if same: comp += 1
            else: surv.append((choice, I.dimension() - 2)); SURV.append((choice, I, R, dict(val)))
    return nunit, comp, surv
SURV = []
t0 = time.time()
print('config %d: v_P = %s; pairs %s; extra relations %d; nq = %d; %s' % (idx, [sorted(v) for v in vsets], pairs, len(extra), nq, F0)); sys.stdout.flush()
tot = []
for ninf in range(nq + 1):
    nunit, comp, surv = run(ninf)
    print('  roots of t00 at oo: %d: unit %d, composite %d, OTHER survivors %d %s (%.0f s)' % (ninf, nunit, comp, len(surv), surv[:3], time.time() - t0)); sys.stdout.flush()
    tot.append(len(surv))
import random
def classify(P, R, forms):
    G = R.gens_dict()
    names = [str(v) for v in R.gens()]
    R2 = PolynomialRing(R.base_ring(), names + ['T', 'W2'], order='degrevlex'); G2 = R2.gens_dict()
    Pj = R2.ideal([R2(str(g)) for g in P.gens()])
    fs = [R2(str(f)) for f in forms]
    M = matrix(R2, [[f.coefficient({G2['t']: d - j, G2['s']: j}) for j in range(d + 1)] for f in fs])
    lowrank = True
    for r3 in list(itertools.combinations(range(len(fs)), 3))[:6]:
        for c3 in itertools.combinations(range(d + 1), 3):
            if M.matrix_from_rows_and_columns(list(r3), list(c3)).det() not in Pj: lowrank = False; break
        if not lowrank: break
    if lowrank: return 'rank<=2'
    bp1 = Pj + R2.ideal([f.subs({G2['t']: G2['T'], G2['s']: 1}) for f in fs])
    bp2 = Pj + R2.ideal([f.subs({G2['t']: 1, G2['s']: 0}) for f in fs])
    if not bp1.is_one() or not bp2.is_one(): return 'base point'
    comp_ = True
    for _ in range(2):
        t1 = R.base_ring()(random.randrange(2, 1000))
        ev = lambda f, x: f.subs({G2['t']: x, G2['s']: 1})
        eqs = [ev(fs[0], t1) * ev(f, G2['T']) - ev(f, t1) * ev(fs[0], G2['T']) for f in fs[1:]]
        J = Pj + R2.ideal(eqs) + R2.ideal([G2['W2'] * (G2['T'] - t1) - 1])
        if J.is_one(): comp_ = False
    return 'composite' if comp_ else 'CANDIDATE'
CAND = []
for choice, I, R, val in SURV:
    try: primes = I.minimal_associated_primes()
    except Exception as ex: print('   survivor', choice, 'decomposition failed', ex); CAND.append(choice); continue
    res = []
    for Pr in primes:
        dm = Pr.dimension() - 2
        if dm > 0: res.append('dim%d' % dm); continue
        res.append(classify(Pr, R, [val[c] for c in CELLS]))
    print('   survivor', choice, ':', res); sys.stdout.flush()
    if 'CANDIDATE' in res: CAND.append(choice)
print('RESULT config %d: %d candidate genuine solutions %s' % (idx, len(CAND), CAND[:5]))
