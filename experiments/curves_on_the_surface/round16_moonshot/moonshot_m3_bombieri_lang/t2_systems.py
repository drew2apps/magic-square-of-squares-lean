"""Written by an AI model, not read by a person.

M3, step T2 of the classification of (1,1)-curves (MOONSHOT_M3.md, section 4).

A curve Gamma: t = (a x + b)/(c x + d), ad - bc != 0, on B = P^1 x P^1 meets each of the eight branch graphs
t = (A x + B)/(C x + D) in two points; it is tangent to the graph iff
    disc = (aD + bC - cB - dA)^2 - 4 (aC - cA)(bD - dB) = 0.
A form F_j (j = 0, 8, L, U; two conjugate graphs each) has even order at every point of Gamma iff
    (a) Gamma is tangent to both graphs of F_j (at points that are not the two crossing points of the graphs), or
    (b) Gamma passes through both crossing points of the two graphs.
This script decides, by Groebner bases over Q (real and imaginary parts of the discriminants) and by gcds in
one variable, whether some irreducible (1,1)-curve satisfies (a) or (b) for BOTH forms of one type ({0,8} or
{L,U}).  Uses sympy only.  Run from the repository root:
    python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/t2_systems.py
"""
import sympy as sp

a, b, c, d, w, lam = sp.symbols('a b c d w lam')
I = sp.I
GRAPHS = {}
for name, sg in (('+', 1), ('-', -1)):
    s = sg * I
    GRAPHS['0' + name] = (s, 0, 0, 1)
    GRAPHS['8' + name] = (0, s, 1, 0)
    GRAPHS['L' + name] = (1 - s, 1 + s, 1 + s, 1 - s)
    GRAPHS['U' + name] = (1 - s, -(1 + s), 1 + s, -(1 - s))


def disc(k, aa=a, bb=b, cc=c, dd=d):
    A, B, C, D = GRAPHS[k]
    return sp.expand((aa * D + bb * C - cc * B - dd * A)**2 - 4 * (aa * C - cc * A) * (bb * D - dd * B))


def re_im(p):
    p = sp.expand(p)
    re = sp.expand(p.subs(I, 0))
    im = sp.expand((p - re) / I)
    assert sp.expand(re + I * im - p) == 0 and not im.has(I) and not re.has(I)
    return [re, im]


out = []
ok = True
# sanity: the graphs are what the forms say (F0 = m^2 v^2 + n^2 u^2 etc. vanish on them)
x, t = sp.symbols('x t')
FORMS = {'0': x**2 + t**2, '8': 1 + x**2 * t**2,
         'L': (x + 1)**2 * (t - 1)**2 + (x - 1)**2 * (t + 1)**2,
         'U': (x - 1)**2 * (t - 1)**2 + (x + 1)**2 * (t + 1)**2}
for k, (A, B, C, D) in GRAPHS.items():
    val = sp.simplify(FORMS[k[0]].subs(t, (A * x + B) / (C * x + D)))
    ok &= (val == 0)
out.append('graphs lie on the forms: %s' % ok)

# (a,a): tangent to the four graphs of one type
for typ in ('08', 'LU'):
    eqs = []
    for j in typ:
        for sgn in '+-':
            eqs += re_im(disc(j + sgn))
    eqs.append(w * (a * d - b * c) - 1)
    G = sp.groebner(eqs, a, b, c, d, w, order='grevlex', domain=sp.QQ)
    triv = (list(G.exprs) == [1])
    out.append('type %s, (a,a): tangent to all four graphs, irreducible: Groebner basis is [1]: %s' % (typ, triv))
    ok &= triv

# (a,b): through both crossing points of F_j, tangent to both graphs of the other form of the type
PENCILS = {'0': (lam, 0, 0, 1),          # through (0,0), (oo,oo):  t = lam x
           '8': (0, lam, 1, 0),          # through (0,oo), (oo,0):  t = lam / x
           'L': (lam, 1, 1, lam),        # through (1,1), (-1,-1):  t = (lam x + 1)/(x + lam)
           'U': (lam, 1, -1, -lam)}      # through (1,-1), (-1,1):  t = -(lam x + 1)/(x + lam)
for j in '08LU':
    aa, bb, cc, dd = PENCILS[j]
    # the pencil really passes through both crossing points of the two graphs of F_j
    Ap, Bp, Cp, Dp = GRAPHS[j + '+']
    Am, Bm, Cm, Dm = GRAPHS[j + '-']
    cross = sp.Poly(sp.expand((Ap * x + Bp) * (Cm * x + Dm) - (Am * x + Bm) * (Cp * x + Dp)), x)
    onp = sp.expand((aa * x + bb) * (Cp * x + Dp) - (cc * x + dd) * (Ap * x + Bp))
    # crossing points are the roots of 'cross' (or x = oo when its degree drops); the pencil's intersection with the
    # graph '+' must contain them for every lam: onp divisible by cross as polynomials in x (same degree pattern)
    q, r = sp.div(sp.Poly(onp, x), cross)
    ok &= (r.as_expr() == 0)
    partner = {'0': '8', '8': '0', 'L': 'U', 'U': 'L'}[j]
    dp = sp.Poly(disc(partner + '+', aa, bb, cc, dd), lam, extension=I)
    dm = sp.Poly(disc(partner + '-', aa, bb, cc, dd), lam, extension=I)
    g = sp.gcd(dp, dm)
    # roots of the gcd at which the member is reducible (det = 0) do not count
    detp = sp.factor(aa * dd - bb * cc)
    detpoly = sp.Poly(sp.expand(aa * dd - bb * cc), lam, extension=I)
    rem = sp.rem(sp.Poly(detpoly.as_expr()**max(1, g.degree()), lam, extension=I), g)
    only_reducible = (rem.as_expr() == 0)
    out.append('form %s through both crossing points (pencil %s, det = %s), tangent to both graphs of %s: '
               'degrees of the two discriminants in lam: %d, %d; gcd = %s; every root of the gcd is a root of '
               'det (reducible member): %s'
               % (j, PENCILS[j], detp, partner, dp.degree(), dm.degree(), sp.factor(g.as_expr()), only_reducible))
    ok &= only_reducible
    # member lam = oo: (1,0,0,0)-type limits: t = x*oo is reducible for '0','8'; for L, U: t = x resp. t = -x
    if j in 'LU':
        lim = {'L': (1, 0, 0, 1), 'U': (1, 0, 0, -1)}[j]
        vals = [sp.simplify(disc(partner + sgn, *lim)) for sgn in '+-']
        out.append('  member lam = oo of the pencil of %s (t = %sx): discriminants with the graphs of %s: %s'
                   % (j, '' if j == 'L' else '-', partner, vals))
        ok &= all(v != 0 for v in vals)
# (b,b): impossible for an irreducible curve (two of the four points lie on one fibre): by hand in the text.
print('\n'.join(out))
print('# matches' if ok else '# DIFFERS')
