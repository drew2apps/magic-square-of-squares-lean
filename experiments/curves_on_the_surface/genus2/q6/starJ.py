"""Written by an AI model (g2), not read by a person.
d = 8, K0 = the six cells off the main diagonal (class J; configs #7, 18, 19, 35, 37, 38, 67, 70 and, with (1,1) also
totally even, #3, 11, 12).  K0 consists of three antipodal pairs k = 1: (-1,0)/(1,0), 2: (0,-1)/(0,1), 3: (-1,1)/(1,-1);
F := 2 E o f = s_c^2 + s_{-c}^2 for each pair, so with P_k = s_{c-} + i s_{c+}, P_k P_k' = F, and by unique
factorisation P_k = lam_k D(S_k), P_k' = lam_k^{-1} D(S_k^c) for a sub-multiset S_k (4 roots) of the roots of F
(F normalised to the product of its root forms; S_k up to complement = the sign of s_{c+}).  The third relation of K0:
l_{1,-1} - l_{-1,1} = (l_{1,0} - l_{-1,0}) - (l_{0,1} - l_{0,-1}), i.e. sum_k eps_k (mu_k D_k^2 + nu_k D_k'^2) = 0 with
eps = (1, -1, -1), mu_k = lam_k^2, mu_k nu_k = 1.  For a genus-2 curve the centre cell is in a non-zero class with
|u_00| in {2, 4} (all J-configurations, configs2n_d8_g2.json), so F has exactly 2 or 4 roots of odd multiplicity:
14 multiplicity patterns.  PGL_2 fixes three distinct roots at oo, 0, 1 (patterns with two distinct roots 0, oo: the
residual torus fixes mu_1 = 1 when it acts on it).  Systems with S_j = S_k or S_k^c (j != k) are composite maps,
S_k = S_k^c degenerate (Gamma in a line); both skipped.  Over Q (Singular).  Every non-unit system: minimal
associated primes; each 0-dimensional prime -> a point over a number field -> the curve, birationality and the exact
(b, r, genus).  usage: starJ.py [p] [norel] [d6] [allpat]   (p = 0: Q; norel: control without the third relation; d6: plane degree 6
(cubic square roots); allpat: every multiplicity pattern of F, no genus-2 restriction)"""
import sys, itertools, time
from sage.all__sagemath_singular import QQ, GF, PolynomialRing, matrix, CyclotomicField, Partitions
P0 = int(sys.argv[1]) if len(sys.argv) > 1 else 0
DEG = 6 if 'd6' in sys.argv else 8; HALF = DEG // 2
ALLPAT = 'allpat' in sys.argv
NOREL = 'norel' in sys.argv
BASE = QQ if P0 == 0 else GF(P0)
EPS = (1, -1, -1)
def patterns():
    out = []
    for lam in Partitions(DEG):
        lam = list(lam)
        if ALLPAT or sum(1 for x in lam if x % 2) in (2, 4): out.append(tuple(sorted(lam, reverse=True)))
    return out
def submultisets(m):
    return [a for a in itertools.product(*[range(x + 1) for x in m]) if sum(a) == HALF]
def canon(a, m): return min(a, tuple(x - y for x, y in zip(m, a)))
def triples(m):
    subs = sorted(set(canon(a, m) for a in submultisets(m)))
    subs = [a for a in subs if a != tuple(x - y for x, y in zip(m, a))]          # drop self-complementary
    groups = {}
    for i, x in enumerate(m): groups.setdefault(x, []).append(i)
    perms = []
    for combo in itertools.product(*[itertools.permutations(g) for g in groups.values()]):
        sig = list(range(len(m)))
        for g, pg in zip(groups.values(), combo):
            for a_, b_ in zip(g, pg): sig[a_] = b_
        perms.append(sig)
    seen = set(); out = []
    for tr in itertools.product(subs, repeat=3):
        if len(set(tr)) < 3: continue                                           # repeated root set: composite
        key = min(tuple(canon(tuple(a[sig[i]] for i in range(len(m))), m) for a in tr) for sig in perms)
        if key in seen: continue
        seen.add(key); out.append(tr)
    return out
def build(m, tr):
    k = len(m); nx = max(0, k - 3)
    names = ['x%d' % i for i in range(nx)] + ['mu1', 'mu2', 'mu3', 'nu1', 'nu2', 'nu3', 'zz', 't', 's']
    R = PolynomialRing(BASE, names, order='degrevlex'); G = R.gens_dict(); t, s = G['t'], G['s']
    if k >= 3: roots = [s, t, t - s] + [t - G['x%d' % i] * s for i in range(nx)]
    else: roots = [s, t]
    def D(a): 
        out = R(1)
        for r_, e in zip(roots, a): out *= r_ ** e
        return out
    rel = 0
    for kk, a in enumerate(tr):
        ac = tuple(x - y for x, y in zip(m, a))
        rel += EPS[kk] * (G['mu%d' % (kk + 1)] * D(a) ** 2 + G['nu%d' % (kk + 1)] * D(ac) ** 2)
    eqs = [] if NOREL else [rel.coefficient({t: DEG - j, s: j}) for j in range(DEG + 1)]
    eqs += [G['mu%d' % i] * G['nu%d' % i] - 1 for i in (1, 2, 3)]
    xs = [G['x%d' % i] for i in range(nx)]
    nd = R(1)
    for i in range(nx):
        nd *= xs[i] * (xs[i] - 1)
        for j in range(i + 1, nx): nd *= xs[i] - xs[j]
    eqs.append(G['zz'] * nd - 1)
    if k == 2:                                                       # residual torus t -> lam t (weight 2 a_1 - m_1)
        w = [2 * a[1] - m[1] for a in tr]
        i0 = next((i for i in range(3) if w[i] != 0), None)
        if i0 is not None: eqs.append(G['mu%d' % (i0 + 1)] - 1)
    return R, R.ideal(eqs), roots, D
def point_and_genus(R, Pr, m, tr, roots):
    """exact: a point of the 0-dimensional prime Pr over a number field, then the curve's data."""
    from sage.all__sagemath_singular import NumberField
    names = [str(v) for v in R.gens()][:-2]
    Rq = PolynomialRing(QQ, names, order='lex'); I = Rq.ideal([Rq(str(g)) for g in Pr.gens()])
    K = CyclotomicField(4); ii = K.gen()
    # successive elimination: last variable first
    vals = {}; F_ = K; emb = lambda c: c
    for v in reversed(Rq.gens()):
        sub = {Rq(n): vals[n] for n in vals}
        Ru = PolynomialRing(F_, 'X'); X = Ru.gen()
        g = Ru(0)
        for gen in I.gens():
            h = 0
            for c, mono in zip(gen.coefficients(), gen.monomials()):
                term = emb(c)
                ok = True
                for vv, e in zip(Rq.gens(), mono.exponents()[0]):
                    if e == 0: continue
                    if vv == v: term *= X ** e
                    elif str(vv) in vals: term *= vals[str(vv)] ** e
                    else: ok = False
                if not ok: h = None; break
                h += term
            if h is None: continue
            g = g.gcd(Ru(h))
        if g == 0 or g.degree() == 0: return 'elimination failed at %s' % v
        f = min([f for f, e in g.factor()], key=lambda f: f.degree())
        if f.degree() == 1: val = -f[0] / f[1]
        else:
            F2 = F_.extension(f, 'c'); A0 = F2.absolute_field('a'); fromA0, toA0 = A0.structure()
            A, fromA, toA = A0.optimized_representation()
            old = emb; conv = lambda c, F2=F2, toA0=toA0, toA=toA: toA(toA0(F2(c)))
            vals = {n: conv(vals[n]) for n in vals}; ii = conv(ii)
            emb = lambda c, old=old, conv=conv: conv(old(c)); val = toA(toA0(F2.gen())); F_ = A
        vals[str(v)] = val
    A = F_; R2 = PolynomialRing(A, 't,s'); t, s = R2.gens()
    k = len(m); nx = max(0, k - 3)
    rts = [s, t, t - s] + [t - vals['x%d' % i] * s for i in range(nx)] if k >= 3 else [s, t]
    def D(a):
        out = R2(1)
        for r_, e in zip(rts, a): out *= r_ ** e
        return out
    Fq = D(m); S = {}
    cells = [((-1, 0), (1, 0)), ((0, -1), (0, 1)), ((-1, 1), (1, -1))]
    for kk, a in enumerate(tr):
        ac = tuple(x - y for x, y in zip(m, a)); mu = vals['mu%d' % (kk + 1)]
        # P = lam D, P' = lam^-1 D', lam^2 = mu: work with lam via sqrt in a further extension if needed
        Ru = PolynomialRing(A, 'Y'); Y = Ru.gen(); fl = (Y ** 2 - mu).factor()
        lin = [f for f, e in fl if f.degree() == 1]
        if not lin:
            return 'need sqrt(mu) extension (not implemented)'
        lam = -lin[0][0]
        P, Pp = lam * D(a), D(ac) / lam
        S[cells[kk][0]] = (P + Pp) / 2; S[cells[kk][1]] = (P - Pp) / (2 * ii)
    L = {c: S[c] ** 2 for c in S}
    E = Fq / 2; al = (L[(1, 0)] - L[(-1, 0)]) / 2; be = (L[(0, 1)] - L[(0, -1)]) / 2
    forms = {(i, j): E + i * al + j * be for i in (-1, 0, 1) for j in (-1, 0, 1)}
    for c in S: assert forms[c] == L[c], 'K0 forms inconsistent at %s' % (c,)
    return curve_data(A, [forms[(i, j)] for i in (-1, 0, 1) for j in (-1, 0, 1)], (E, al, be), t, s)
def curve_data(A, forms, phi, t, s):
    Rt = PolynomialRing(A, 'T'); T = Rt.gen()
    fz = [Rt(f.subs({t: T, s: 1})) for f in phi]; b0 = fz[0].gcd(fz[1]).gcd(fz[2]); fz = [f // b0 for f in fz]
    bir = False
    for z0 in (2, 3, 5, 7, 11):
        v0 = [f(z0) for f in fz]
        if all(x == 0 for x in v0): continue
        g = Rt(0)
        for i in range(3):
            for j in range(i + 1, 3): g = g.gcd(fz[i] * v0[j] - fz[j] * v0[i])
        if g.degree() == 1: bir = True; break
    us = []; labels = {}
    for f in forms:
        if f == 0: return ('zero form', bir)
        g = Rt(f.subs({t: T, s: 1})); u = set()
        if (DEG - g.degree()) % 2: u.add('inf'); labels['inf'] = 1
        for fac, e in g.factor():
            if e % 2: u.add(str(fac)); labels[str(fac)] = fac.degree()
        us.append(frozenset(u))
    b = sum(labels.values()); labs = sorted(labels)
    Mx = [[1 if l in u else 0 for l in labs] for u in us]
    rows = [[(x - y) % 2 for x, y in zip(rw, Mx[0])] for rw in Mx[1:]]
    r = matrix(GF(2), rows).rank() if labs else 0
    return ((b, r, 1 + 2 ** r * (b - 4) / 4), 'birational' if bir else 'NOT birational')
t0 = time.time(); tot = 0; nonunit = []
for m in patterns():
    trs = triples(m); cnt = {'unit': 0, 'nonunit': 0}
    for tr in trs:
        R, I, roots, D = build(m, tr); tot += 1
        if I.is_one(): cnt['unit'] += 1; continue
        cnt['nonunit'] += 1
        dim = I.dimension() - 2
        line = '   pattern %s triple %s: NON-UNIT, dim %d' % (m, tr, dim)
        if not NOREL and P0 == 0:
            res = []
            for Pr in I.minimal_associated_primes():
                dp = Pr.dimension() - 2
                if dp > 0: res.append('prime of dim %d' % dp); continue
                try: res.append(point_and_genus(R, Pr, m, tr, roots))
                except Exception as ex: res.append('ERROR %s' % ex)
            line += ' -> ' + str(res)
        nonunit.append(line); print(line); sys.stdout.flush()
    print('pattern %s: %d systems, %s (%.0f s)' % (m, len(trs), cnt, time.time() - t0)); sys.stdout.flush()
print('RESULT: %d systems, %d non-unit%s' % (tot, len(nonunit), ' (control: third relation dropped)' if NOREL else ''))
