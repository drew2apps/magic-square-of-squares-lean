"""Written by an AI model (z50), not read by a person.

z50: own models of the six curves (same construction as z50_run_descent.py), with the known rational points and
quadratic pairs as divisors on the monic odd model, and maps back to the problem's coordinate.
"""
from z50_jac import pari, X

def Sm(m, z):
    a, b = pari(1), z
    if m == 0:
        return a
    for _ in range(m - 1):
        a, b = b, z * b - a
    return b

def diag_H(k):
    t = pari('t')
    def Im_pow(m):
        return pari.imag(pari.Pol((1 + pari('I') * t)**m, 't'))
    N = Im_pow(2 * k) + (1 + t**2) * Im_pow(2 * k - 2)
    Ht = (1 + t**2)**(2 * k) - N**2
    H = pari.substpol(Ht, 't^2', X)
    P = (1 + t**2)**k + N
    return H, P

def monic_odd(F):
    n = int(pari.poldegree(F))
    c = pari.pollead(F)
    fm = pari.simplify(pari.substpol(F, 'x', X / c) * c**(n - 1))
    return fm, c

def model(fam, k):
    """returns dict: f (monic odd), c, orig (the original even/odd equation in x), tomodel(x0)->X', toorig(X')->x,
    ylift(x0): Y' from y, known: list of (label, x0), quad: list of quadratic polynomials in x"""
    n = 2 * k - 1
    d = {}
    if fam == 'D1':
        H, Pt = diag_H(k)
        h = pari.divrem(H, X - 1)[0]
        ht = pari.simplify(pari.substpol(h, 'x', 1 + 1 / X) * X**n)
        f, c = monic_odd(ht)
        d.update(f=f, c=c, orig=H, Pt=Pt)
        d['tomodel'] = lambda x0: pari(0) if x0 == 'inf' else c / (pari(x0) - 1)
        d['toorig'] = lambda Xp: 'inf' if Xp == 0 else 1 + c / Xp
        d['known'] = ['0', '-1', '3', '1/3', 'inf']
        d['quad'] = {4: ['x^2 - 6*x + 1'], 5: ['x^2 - 6*x + 1', 'x^2 - 10*x + 5', '5*x^2 - 10*x + 1'],
                     6: ['x^2 - 10*x + 5', '5*x^2 - 10*x + 1', 'x^2 - 14*x + 1']}[k]
    elif fam == 'C1':
        f1 = 4 + X * Sm(k - 1, X + 2)**2
        d.update(f=f1, c=pari(1), orig=f1, f1=f1)
        d['tomodel'] = lambda x0: pari(x0)
        d['toorig'] = lambda Xp: Xp
        d['known'] = [str(a) for a in range(-4, 1)]
        d['quad'] = []
    elif fam == 'C2':
        f1 = 4 + X * Sm(k - 1, X + 2)**2
        F = pari.simplify(pari.substpol(f1, 'x', -1 / X) * X**n)
        f, c = monic_odd(F)
        d.update(f=f, c=c, orig=-X * f1, f1=f1)
        d['tomodel'] = lambda x0: -c / pari(x0)
        d['toorig'] = lambda Xp: 'inf' if Xp == 0 else -c / Xp
        d['known'] = [str(a) for a in range(-4, 0)]
        d['quad'] = []
    d['fam'], d['k'], d['g'] = fam, k, k - 1
    return d

def known_points(d):
    """rational affine non-Weierstrass points (X', Y') of the monic model coming from the known x0 (both signs)"""
    f = d['f']
    pts = []
    for x0 in d['known']:
        Xp = d['tomodel'](x0)
        Y2 = pari.subst(f, 'x', Xp)
        if Y2 == 0 or not pari.issquare(Y2):
            continue
        Y = pari.sqrtint(pari.numerator(Y2)) / pari.sqrtint(pari.denominator(Y2)) if pari.type(Y2) == 't_FRAC' else pari.sqrtint(Y2)
        assert Y * Y == Y2
        pts.append((x0, Xp, Y))
    return pts

def quad_divisors(d):
    """for each quadratic x-polynomial q: the divisor (u, v) on the monic model of the pair of conjugate points"""
    f = d['f']
    out = []
    for q in d['quad']:
        qp = pari(q)
        a_, b_, c_ = [pari.polcoef(qp, i) for i in (2, 1, 0)]
        Dq = b_**2 - 4 * a_ * c_
        y = pari('y')
        mod = y**2 - Dq
        xr = pari.Mod((-b_ + y) / (2 * a_), mod)
        Xp = d['c'] / (xr - 1)          # D1 only
        Y2 = pari.subst(f, 'x', Xp)
        nf = pari.nfinit(mod)
        fa = pari.nffactor(nf, X**2 - pari.lift(Y2))
        assert int(pari.matsize(fa)[0]) == 2, "no point over the quadratic field"
        Yr = -pari.polcoef(fa[0][0], 0, 'x')
        Ym = pari.Mod(pari.lift(Yr), mod)
        assert Ym**2 == Y2
        u = pari.minpoly(Xp)
        # v = a + b X through (Xp, Ym) and conjugate
        Xl, Yl = pari.lift(Xp), pari.lift(Ym)
        x0, x1 = pari.polcoef(Xl, 0, 'y'), pari.polcoef(Xl, 1, 'y')
        y0, y1 = pari.polcoef(Yl, 0, 'y'), pari.polcoef(Yl, 1, 'y')
        bb = y1 / x1
        aa = y0 - bb * x0
        v = aa + bb * X
        assert pari.divrem(f - v * v, u)[1] == 0
        out.append((q, (u, v), Dq))
    return out
