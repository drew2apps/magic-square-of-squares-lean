"""Written by an AI model (g2), not read by a person.
Exact follow-up for the non-unit cases of star_kt.py: over Q, minimal associated primes of the case; for each
0-dimensional prime a point over a number field (projection to the variables I2, rho, l*, m*, g*), the nine forms
l_c o f, a check that every cell of K0 is a square, birationality (fibre test after removing base points) and the
exact (b, r, genus) by factorisation over the number field.  Positive-dimensional primes are reported.
usage: star_kt_genus.py "K0" "key"   (key as printed by star_kt.py: pat|rcase|choice|ks)"""
import sys
key = sys.argv[2]; sys.argv = [sys.argv[0], sys.argv[1], '0']
exec(open('star_kt.py').read().split("if __name__ == '__main__':")[0])
from sage.all__sagemath_singular import NumberField
parts = key.split('|'); pat, rc, choice, ks = parts[:4]; rc = int(rc); choice = eval(choice); ks = eval(ks)
spec = eval(parts[4]) if len(parts) > 4 else None
R, I, sq, form = build(pat, rc, choice, ks, spec)
names = [str(v) for v in R.gens()]
keep = [n for n in names if n in ('I2', 'rho') or n[0] in 'lmg']
def ext(F_, f):
    if f.degree() == 1: return F_, -f[0] / f[1], (lambda c: c)
    F2 = F_.extension(f, 'c'); A0 = F2.absolute_field('a'); fromA0, toA0 = A0.structure()
    A, fromA, toA = A0.optimized_representation()
    return A, toA(toA0(F2.gen())), (lambda c, F2=F2, toA0=toA0, toA=toA: toA(toA0(F2(c))))
def point(Pr):
    J = Pr.elimination_ideal([R.gens_dict()[n] for n in names if n not in keep and n not in ('t', 's')])
    Rq = PolynomialRing(QQ, keep, order='lex'); Jq = Rq.ideal([Rq(str(g)) for g in J.gens()])
    vals = {}; F_ = QQ; emb = lambda c: c
    for v in reversed(Rq.gens()):
        Ru = PolynomialRing(F_, 'X'); X = Ru.gen(); g = Ru(0)
        for gen in Jq.gens():
            if any(str(w) not in vals and w != v for w in gen.variables()): continue
            h = Ru(0)
            for c, mono in zip(gen.coefficients(), gen.monomials()):
                term = Ru(emb(c))
                for w, e in zip(Rq.gens(), mono.exponents()[0]):
                    if e: term *= (X if w == v else vals[str(w)]) ** e
                h += term
            g = g.gcd(h)
        if g == 0: raise ValueError('variable %s free (positive-dimensional projection)' % v)
        f = min([f for f, e in g.factor()], key=lambda f: f.degree())
        A, val, conv = ext(F_, f)
        vals = {n: conv(vals[n]) for n in vals}; old = emb; emb = lambda c, old=old, conv=conv: conv(old(c))
        vals[str(v)] = val; F_ = A
    return F_, vals, emb
def curve(A, vals, emb):
    R2 = PolynomialRing(A, 't,s'); t2, s2 = R2.gens(); Rt = PolynomialRing(A, 'T'); T = Rt.gen()
    G = R.gens_dict()
    def ev(p):
        out = R2(0)
        for c, mono in zip(p.coefficients(), p.monomials()):
            term = R2(emb(c))
            for w, e in zip(R.gens(), mono.exponents()[0]):
                if not e: continue
                n = str(w)
                term *= (t2 if n == 't' else s2 if n == 's' else vals[n]) ** e
            out += term
        return out
    forms = {(i, j): ev(form((i, j))) for i in (-1, 0, 1) for j in (-1, 0, 1)}
    for c in K0:
        g = Rt(forms[c].subs({t2: T, s2: 1}))
        assert g != 0 and all(e % 2 == 0 for f_, e in g.factor()) and (8 - g.degree()) % 2 == 0, 'K0 cell %s not a square' % (c,)
    E, al, be = forms[(0, 0)], (forms[(1, 0)] - forms[(-1, 0)]) / 2, (forms[(0, 1)] - forms[(0, -1)]) / 2
    fz = [Rt(f.subs({t2: T, s2: 1})) for f in (E, al, be)]; b0 = fz[0].gcd(fz[1]).gcd(fz[2]); fz = [f // b0 for f in fz]
    bir = False
    for z0 in (2, 3, 5, 7, 11, 13):
        v0 = [f(z0) for f in fz]
        if all(x == 0 for x in v0): continue
        g = Rt(0)
        for i in range(3):
            for j in range(i + 1, 3): g = g.gcd(fz[i] * v0[j] - fz[j] * v0[i])
        if g.degree() == 1: bir = True; break
    cert = ''
    if not bir:
        # certificate of non-birationality: a birational octic has at most 42 parameter values with a fibre of size
        # >= 2 (sum of multiplicities of singular points <= 2 delta <= 42); test 48 values
        small = 0
        for z0 in range(2, 50):
            v0 = [f(z0) for f in fz]
            if all(x == 0 for x in v0): continue
            g = Rt(0)
            for i in range(3):
                for j in range(i + 1, 3): g = g.gcd(fz[i] * v0[j] - fz[j] * v0[i])
            if g.degree() == 1: small += 1
        cert = ' (certified: %s)' % ('every one of 48 test fibres has >= 2 points' if small == 0 else 'NOT certified, %d singleton fibres' % small)
    us = []; labels = {}
    for c in sorted(forms):
        g = Rt(forms[c].subs({t2: T, s2: 1})); u = set()
        if g == 0: return 'zero form'
        if (8 - g.degree()) % 2: u.add('inf'); labels['inf'] = 1
        for fac, e in g.factor():
            if e % 2: u.add(str(fac)); labels[str(fac)] = fac.degree()
        us.append(frozenset(u))
    b = sum(labels.values()); labs = sorted(labels)
    Mx = [[1 if l in u else 0 for l in labs] for u in us]
    rows = [[(x - y) % 2 for x, y in zip(rw, Mx[0])] for rw in Mx[1:]]
    r = matrix(GF(2), rows).rank() if labs else 0
    return ((b, r, 1 + 2 ** r * (b - 4) / 4), 'birational' if bir else 'NOT birational (base points removed)' + cert)
import time; t0 = time.time()
print('K0', K0, 'case', key, 'unit:', I.is_one()); sys.stdout.flush()
for Pr in I.minimal_associated_primes():
    dp = Pr.dimension() - 2
    if dp > 0: print('  prime of dimension', dp); continue
    try:
        A, vals, emb = point(Pr)
        print('  0-dim prime: field degree %d: %s (%.0f s)' % (A.absolute_degree(), curve(A, vals, emb), time.time() - t0))
    except Exception as ex: print('  0-dim prime: ERROR %s' % ex)
    sys.stdout.flush()
