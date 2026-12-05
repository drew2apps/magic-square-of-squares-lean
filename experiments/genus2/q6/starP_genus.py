"""Written by an AI model (g2), not read by a person.
Exact follow-up for the non-unit systems of starP.py (and starJ.py-type data): over Q, minimal associated primes of
the system for (K0, pattern m, root-set pair); for each 0-dimensional prime, a point over a number field of the
projection to (x, mu, nu); the nine forms l_c o f (they depend only on mu_k, nu_k: s_{c-}^2 = (mu D^2 + 2F + nu D'^2)/4,
s_{c+}^2 = (2F - mu D^2 - nu D'^2)/4); the extra cells are checked to be squares; birationality (fibre test after
removing base points); exact (b, r, genus) by factorisation over the number field.
usage: starP_genus.py 'K0' 'm' 'S1' 'S2' 'k1,k2'   e.g. starP_genus.py '-1,1;0,-1;...' '5,1,1,1' '2,0,1,1' '2,1,0,1' '2,2'"""
import sys, itertools, time
sys_argv = list(sys.argv)
sys.argv = [sys_argv[0], sys_argv[1], '0']
exec(open('starP.py').read().split('def work(m, tr, ks, q):')[0])
m = tuple(int(x) for x in sys_argv[2].split(',')); tr = (tuple(int(x) for x in sys_argv[3].split(',')), tuple(int(x) for x in sys_argv[4].split(',')))
KSC = tuple(int(x) for x in sys_argv[5].split(',')) if len(sys_argv) > 5 else None
R, I = build(m, tr, KSC)
print('system: K0', K0, 'pattern', m, 'pair', tr, 'case k', KSC, 'unit:', I.is_one()); sys.stdout.flush()
names = [str(v) for v in R.gens()]
keep = [n for n in names if n[0] in 'xmn']                       # x*, mu*, nu*
def ext(F_, f):
    if f.degree() == 1: return F_, -f[0] / f[1], (lambda c: c)
    F2 = F_.extension(f, 'c'); A0 = F2.absolute_field('a'); fromA0, toA0 = A0.structure()
    A, fromA, toA = A0.optimized_representation()
    return A, toA(toA0(F2.gen())), (lambda c, F2=F2, toA0=toA0, toA=toA: toA(toA0(F2(c))))
def point(Pr):
    J = Pr.elimination_ideal([R.gens_dict()[n] for n in names if n not in keep])
    Rq = PolynomialRing(QQ, keep, order='lex'); Jq = Rq.ideal([Rq(str(g)) for g in J.gens()])
    vals = {}; F_ = QQ; emb = lambda c: c
    for v in reversed(Rq.gens()):
        Ru = PolynomialRing(F_, 'X'); X = Ru.gen(); g = Ru(0)
        for gen in Jq.gens():
            vs = [str(w) for w in gen.variables()]
            if any(w not in vals and w != str(v) for w in vs): continue
            h = Ru(0)
            for c, mono in zip(gen.coefficients(), gen.monomials()):
                term = Ru(emb(c))
                for w, e in zip(Rq.gens(), mono.exponents()[0]):
                    if e: term *= (X if w == v else vals[str(w)]) ** e
                h += term
            g = g.gcd(h)
        if g == 0 or g.degree() < 1: raise ValueError('elimination failed at %s' % v)
        f = min([f for f, e in g.factor()], key=lambda f: f.degree())
        A, val, conv = ext(F_, f)
        vals = {n: conv(vals[n]) for n in vals}; old = emb; emb = lambda c, old=old, conv=conv: conv(old(c))
        vals[str(v)] = val; F_ = A
    return F_, vals
def data(A, vals):
    R2 = PolynomialRing(A, 't,s'); t, s = R2.gens(); k = len(m); nx = max(0, k - 3)
    rts = ([s, t, t - s] + [t - vals['x%d' % i] * s for i in range(nx)]) if k >= 3 else [s, t]
    def D(a):
        out = R2(1)
        for r_, e in zip(rts, a): out *= r_ ** e
        return out
    F = D(m); L = {}
    for kk, a in enumerate(tr):
        ac = tuple(x - y for x, y in zip(m, a)); mu, nu = vals['mu%d' % (kk + 1)], vals['nu%d' % (kk + 1)]
        Qk = mu * D(a) ** 2 + nu * D(ac) ** 2
        L[pairs[kk][0]] = (Qk + 2 * F) / 4; L[pairs[kk][1]] = (2 * F - Qk) / 4
    E = F / 2
    (cm1, cp1), (cm2, cp2) = pairs
    M = matrix(A, [[cp1[0], cp1[1]], [cp2[0], cp2[1]]])
    rhs1 = (L[cp1] - L[cm1]) / 2; rhs2 = (L[cp2] - L[cm2]) / 2           # = i alpha + j beta
    Mi = M.inverse()
    al = Mi[0, 0] * rhs1 + Mi[0, 1] * rhs2; be = Mi[1, 0] * rhs1 + Mi[1, 1] * rhs2
    forms = {(i, j): E + i * al + j * be for i in (-1, 0, 1) for j in (-1, 0, 1)}
    for c in L: assert forms[c] == L[c]
    Rt = PolynomialRing(A, 'T'); T = Rt.gen()
    for c in extra:
        g = Rt(forms[c].subs({t: T, s: 1})); assert all(e % 2 == 0 for f_, e in g.factor()) and (8 - g.degree()) % 2 == 0, 'extra cell not a square'
    phi = (E, al, be)
    fz = [Rt(f.subs({t: T, s: 1})) for f in phi]; b0 = fz[0].gcd(fz[1]).gcd(fz[2]); fz = [f // b0 for f in fz]
    bir = False
    for z0 in (2, 3, 5, 7, 11, 13):
        v0 = [f(z0) for f in fz]
        if all(x == 0 for x in v0): continue
        g = Rt(0)
        for i in range(3):
            for j in range(i + 1, 3): g = g.gcd(fz[i] * v0[j] - fz[j] * v0[i])
        if g.degree() == 1: bir = True; break
    us = []; labels = {}
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            g = Rt(forms[(i, j)].subs({t: T, s: 1})); u = set()
            if g == 0: return 'zero form'
            if (8 - g.degree()) % 2: u.add('inf'); labels['inf'] = 1
            for fac, e in g.factor():
                if e % 2: u.add(str(fac)); labels[str(fac)] = fac.degree()
            us.append(frozenset(u))
    b = sum(labels.values()); labs = sorted(labels)
    Mx = [[1 if l in u else 0 for l in labs] for u in us]
    rows = [[(x - y) % 2 for x, y in zip(rw, Mx[0])] for rw in Mx[1:]]
    r = matrix(GF(2), rows).rank() if labs else 0
    return ((b, r, 1 + 2 ** r * (b - 4) / 4), 'birational' if bir else 'NOT birational (base points removed)')
t0 = time.time()
for Pr in I.minimal_associated_primes():
    dp = Pr.dimension() - 2
    if dp > 0: print('  prime of dimension', dp); continue
    A, vals = point(Pr)
    print('  0-dim prime: field degree %d; %s (%.0f s)' % (A.absolute_degree(), data(A, vals), time.time() - t0)); sys.stdout.flush()
