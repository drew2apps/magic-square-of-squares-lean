"""Written by an AI model, not read by a person.

Exact verification (sympy) of the statements behind Theorem M3-12 of MOONSHOT_M3.md: the regular symmetric
4-differential omega_4 on the resolution of the surface V of 3x3 magic squares of squares, its web, and the list of
rational curves on V.  Independent of the linear algebra of sd_common.py except for step 0.

Plane: P^2 with coordinates (E : alpha : beta); the nine cells are E + i alpha + j beta, i, j in {-1, 0, 1}; V is
the (Z/2)^8-cover branched on the nine cell lines.  Chart E = 1: a = alpha/E, b = beta/E.
    omega_4 = Q / D,   D = (1-a^2)(1-b^2)(1-(a-b)^2)(1-(a+b)^2),
    Q = (a db - b da)^4 - a^2 db^4 - b^2 da^4 - 3(a^2+b^2) da^2 db^2 + 4ab da db (da^2+db^2) + 3 da^2 db^2.
Steps:
 0. Q/D is the tensor of sd_basis_m4_nu4.txt (found by sd_exact.py 4 nu4) up to a constant.
 1. Regular on the smooth locus of V: along each of the nine lines l the coefficient of (dl)^k ds^(4-k) has a pole
    of order <= floor(k/2) (the centre line E = 0 is checked in the chart alpha = 1).
 2. At each of the eight points where three cell lines meet, the homogeneous degree of the tensor is >= -2, so
    nu = 4*degree + 12 >= 4 = m: regular along the exceptional curves of the 256 nodes.
 3. Web: with db = p da and u = a p - b,  Q = 2 a p u (p^2-1) + (u^2-1)(u^2-3p^2);  C = p (p^2-u^2)/(u^2-1) is a
    first integral of  du/dp = a;  the members u^2 (p + C) = p^3 + C are smooth cubics except for C = 0, oo
    (three concurrent lines) and C = 1, -1 (a line and the conic u^2 = p^2 -+ p + 1).
 4. Linear leaves; the two conics 4(a^2 -+ ab + b^2) = 3 are leaves and are the duals of the conics of step 3.
 5. Genus of the components of the preimage in V of each rational leaf (parity vectors of the nine lines).
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/sd_theorem.py
Needs sympy.  About a minute.
"""
import itertools
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
a, b, da, db, p, u, s, e, c, de, dc, X, Y, Cc = sp.symbols('a b da db p u s e c de dc X Y C')
ok = True
out = []

W0 = a * db - b * da
Q = W0**4 - a**2 * db**4 - b**2 * da**4 - 3 * (a**2 + b**2) * da**2 * db**2 + 4 * a * b * da * db * (da**2 + db**2) \
    + 3 * da**2 * db**2
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
D = sp.Integer(1)
for (i, j) in CELLS:
    if (i, j) != (0, 0):
        D *= (1 + i * a + j * b)

# ---- 0. comparison with the computed tensor -----------------------------------------------------------------
fn = HERE / 'sd_basis_m4_nu4.txt'
line = fn.read_text().splitlines()[1]
P = [sp.sympify(t.replace('^', '**')) for t in line.strip()[1:-1].split(', ')]
L = 1 + 3 * a + 5 * b
Xs, Ys = a / L, b / L
dX = sp.diff(Xs, a) * da + sp.diff(Xs, b) * db
dY = sp.diff(Ys, a) * da + sp.diff(Ys, b) * db
den = sp.Integer(1)
for (i, j) in CELLS:
    den *= (1 + (i - 3) * X + (j - 5) * Y)**2
comp = sp.together((sum(P[k] * dX**k * dY**(4 - k) for k in range(5)) / den).subs({X: Xs, Y: Ys}))
ratio = sp.simplify(comp / (Q / D))
out.append('0. computed tensor / (Q/D) = %s' % ratio)
ok &= bool(ratio.is_number) and ratio != 0


# ---- 1. poles along the lines -----------------------------------------------------------------------------------
def pole_check(num, dvars, den_, coords, line, other):
    """num: polynomial tensor in dvars = (d coords[0], d coords[1]); den_ polynomial; line = c0 + c1 x + c2 y.
    Adapted coordinates f = line, s = other coordinate.  Returns True if the coefficient of df^k ds^(m-k) of
    num/den_ has a pole of order <= floor(k/2) along f = 0."""
    x, y = coords
    dx, dy = dvars
    f, sv, df, ds = sp.symbols('f sv df ds')
    c1, c2 = sp.diff(line, x), sp.diff(line, y)
    c0 = line.subs({x: 0, y: 0})
    if other == x:                      # s = x, y = (f - c0 - c1 s)/c2
        subs = {x: sv, y: (f - c0 - c1 * sv) / c2}
        dsub = {dx: ds, dy: (df - c1 * ds) / c2}
    else:                               # s = y
        subs = {y: sv, x: (f - c0 - c2 * sv) / c1}
        dsub = {dy: ds, dx: (df - c2 * ds) / c1}
    n2 = sp.expand(num.subs(dsub, simultaneous=True).subs(subs, simultaneous=True))
    d2 = sp.factor(den_.subs(subs, simultaneous=True))
    pol = sp.Poly(n2, df, ds)
    m = pol.total_degree()
    good = True
    for (k, l), co in pol.terms():
        g = sp.together(co / d2)
        nn, dd = sp.fraction(sp.cancel(g))
        order = sp.Poly(dd, f).as_expr()
        # pole order = multiplicity of f in the denominator
        mult = 0
        ddp = sp.Poly(dd, f, sv)
        while sp.rem(ddp, sp.Poly(f, f, sv)).is_zero and ddp.total_degree() > 0:
            ddp = sp.quo(ddp, sp.Poly(f, f, sv))
            mult += 1
        if mult > k // 2:
            good = False
    return good


res1 = []
for (i, j) in CELLS:
    if (i, j) == (0, 0):
        continue
    line = 1 + i * a + j * b
    other = a if j != 0 else b
    res1.append(pole_check(Q, (da, db), D, (a, b), line, other))
# chart alpha = 1:  e = E/alpha, c = beta/alpha;  a = 1/e, b = c/e
subs2 = {a: 1 / e, b: c / e}
dsub2 = {da: -de / e**2, db: dc / e - c * de / e**2}
T2 = sp.together(Q.subs(dsub2, simultaneous=True).subs(subs2, simultaneous=True) / D.subs(subs2, simultaneous=True))
N2, D2 = sp.fraction(sp.cancel(T2))
N2, D2 = sp.expand(N2), sp.factor(D2)
res1.append(pole_check(N2, (de, dc), D2, (e, c), e, c))
out.append('1. pole condition along the eight lines of the chart E = 1 and along the centre line: %s' % res1)
ok &= all(res1) and len(res1) == 9
neg = pole_check(db**4, (da, db), D, (a, b), 1 - a, b)
out.append('   negative control: db^4 / D fails the pole condition along a = 1: %s' % (not neg))
ok &= (not neg)
# restriction to the centre line E = 0 (c = beta/alpha): the coefficient of dc^4
co4 = sp.factor(sp.cancel(sp.cancel(T2).subs({de: 0, dc: 1})).subs(e, 0))
out.append('   restriction of omega_4 to the centre line: dc^4 * %s  (= (dc^2/(c(c^2-1)))^2, the fourth power of '
           'the invariant differential of y^2 = c(c^2 - 1), as it must be on the 16 curves of genus 1)' % co4)
ok &= sp.simplify(co4 - 1 / (c**2 * (c**2 - 1)**2)) == 0


# ---- 2. the eight triple points -------------------------------------------------------------------------------
def degree_at(num, dvars, den_, coords, pt):
    x, y = coords
    t = sp.symbols('t')
    n2 = sp.expand(num.subs({x: pt[0] + t * x, y: pt[1] + t * y}, simultaneous=True))
    d2 = sp.expand(den_.subs({x: pt[0] + t * x, y: pt[1] + t * y}, simultaneous=True))
    on = min(m_[0] for m_ in sp.Poly(n2, t).monoms())
    od = min(m_[0] for m_ in sp.Poly(d2, t).monoms())
    return on - od


degs = [degree_at(Q, (da, db), D, (a, b), pt) for pt in ((1, 0), (-1, 0), (0, 1), (0, -1))]
degs += [degree_at(N2, (de, dc), sp.expand(D2), (e, c), pt) for pt in ((0, 0), (0, 1), (0, -1))]
# chart beta = 1: e = E/beta, c = alpha/beta; a = c/e, b = 1/e; the point (0:0:1) is (e, c) = (0, 0)
subs3 = {a: c / e, b: 1 / e}
dsub3 = {da: dc / e - c * de / e**2, db: -de / e**2}
T3 = sp.together(Q.subs(dsub3, simultaneous=True).subs(subs3, simultaneous=True) / D.subs(subs3, simultaneous=True))
N3, D3 = sp.fraction(sp.cancel(T3))
degs.append(degree_at(sp.expand(N3), (de, dc), sp.expand(D3), (e, c), (0, 0)))
out.append('2. homogeneous degree of omega_4 at the eight triple points: %s; nu = 4*degree + 12: %s'
           % (degs, [4 * d_ + 12 for d_ in degs]))
out.append('   control: degree of db^4 / D at (1, 0): %d' % degree_at(db**4, (da, db), D, (a, b), (1, 0)))
ok &= all(4 * d_ + 12 >= 4 for d_ in degs) and len(degs) == 8

# ---- 3. the web ---------------------------------------------------------------------------------------------------
Qp = sp.expand(Q.subs({da: 1, db: p}))
ident = sp.expand(Qp.subs(b, a * p - u) - (2 * a * p * u * (p**2 - 1) + (u**2 - 1) * (u**2 - 3 * p**2)))
out.append('3. Q(a, ap-u; 1, p) = 2apu(p^2-1) + (u^2-1)(u^2-3p^2): %s' % (ident == 0))
ok &= (ident == 0)
Cfun = p * (p**2 - u**2) / (u**2 - 1)
uprime = -(u**2 - 1) * (u**2 - 3 * p**2) / (2 * p * u * (p**2 - 1))
dC = sp.simplify(sp.diff(Cfun, p) + sp.diff(Cfun, u) * uprime)
out.append('   dC/dp along du/dp = -(u^2-1)(u^2-3p^2)/(2pu(p^2-1)) is zero: %s' % (dC == 0))
ok &= (dC == 0)
z = sp.symbols('z')
F = u**2 * (p + Cc * z) - p**3 - Cc * z**3
sing = sp.groebner([sp.diff(F, p), sp.diff(F, u), sp.diff(F, z), F], p, u, z, Cc, order='lex')
# values of C with a singular point: eliminate; affine pieces z = 1 and z = 0, u = 1
vals = set()
for chart in ({z: 1}, {z: 0, u: 1}, {z: 0, p: 1}):
    G = sp.groebner([q.subs(chart) for q in (sp.diff(F, p), sp.diff(F, u), sp.diff(F, z), F)],
                    *[v for v in (p, u, z) if v not in chart], Cc, order='lex')
    last = [g for g in G.exprs if g.free_symbols <= {Cc}]
    vals.add(str([sp.factor(g) for g in last]))
out.append('   singular members of u^2(p + Cz) = p^3 + Cz^3 (finite C), by charts: %s' % sorted(vals))
out.append('   C = 1:  %s;   C = -1:  %s;   C = 0:  %s;   C = oo:  %s'
           % (sp.factor(F.subs({Cc: 1, z: 1})), sp.factor(F.subs({Cc: -1, z: 1})), sp.factor(F.subs({Cc: 0, z: 1})),
              sp.factor(u**2 * z - z**3)))

# ---- 4. leaves ----------------------------------------------------------------------------------------------------
p0, u0 = sp.symbols('p0 u0')
lin = sp.Poly(sp.expand(Qp.subs({b: a * p0 - u0, p: p0})), a)
out.append('4. Q on the line b = p0 a - u0: coefficients in a: %s' % [sp.factor(co) for co in lin.all_coeffs()])
sols = sp.solve([p0 * u0 * (p0**2 - 1), (u0**2 - 1) * (u0**2 - 3 * p0**2)], [p0, u0], dict=True)
out.append('   lines that are leaves (p0, u0): %s; vertical lines a = a0: Q = %s db^4'
           % (sorted(str((d_[p0], d_[u0])) for d_ in sols), sp.factor(Q.subs({da: 0, db: 1}))))
ok &= (len(sols) == 11)
for sg in (1, -1):
    conic = 4 * (a**2 - sg * a * b + b**2) - 3
    # tangent direction: (da, db) = (conic_b, -conic_a)
    val = sp.expand(Q.subs({da: sp.diff(conic, b), db: -sp.diff(conic, a)}, simultaneous=True))
    r = sp.rem(sp.Poly(val, a, b), sp.Poly(conic, a, b), a)   # reduce in a
    # exact divisibility test through a resultant-free route: substitute a parametrisation
    # dual conic u^2 = p^2 - sg p + 1:  a = (2p - sg)/(2u), b = (sg p - 2)/(2u)
    aa, bb = (2 * p - sg) / (2 * u), (sg * p - 2) / (2 * u)
    on = sp.simplify((4 * (aa**2 - sg * aa * bb + bb**2) - 3).subs(u**2, p**2 - sg * p + 1))
    on = sp.simplify(sp.numer(sp.together(4 * (aa**2 - sg * aa * bb + bb**2) - 3)).subs(u, sp.sqrt(p**2 - sg * p + 1)))
    leg = sp.simplify((aa * p - bb - u).subs(u, sp.sqrt(p**2 - sg * p + 1)))
    dual_ok = sp.simplify((sp.diff(sp.sqrt(p**2 - sg * p + 1), p) - aa.subs(u, sp.sqrt(p**2 - sg * p + 1)))) == 0
    leaf = sp.simplify((2 * aa * p * u * (p**2 - 1) + (u**2 - 1) * (u**2 - 3 * p**2)).subs(u, sp.sqrt(p**2 - sg * p + 1)))
    out.append('   conic 4(a^2 %s ab + b^2) = 3: parametrised by the tangent lines of u^2 = p^2 %s p + 1 '
               '(on the conic: %s; u = ap - b: %s; a = du/dp: %s); Q vanishes on it: %s'
               % ('-' if sg == 1 else '+', '-' if sg == 1 else '+', on == 0, leg == 0, dual_ok, leaf == 0))
    ok &= (on == 0 and leg == 0 and dual_ok and leaf == 0)


# ---- 5. genus of the preimages ----------------------------------------------------------------------------------
def genus_over(points_by_line, in_branch=None):
    """points_by_line: for each of the nine lines (or the eight others if the curve is the line in_branch) the
    multiset {point label: multiplicity} of its intersection with the curve.  Characters: even subsets of the
    lines.  Returns (b, r, genus of a component, number of components)."""
    labels = sorted({q for d_ in points_by_line for q in d_})
    vecs = []
    for d_ in points_by_line:
        v = 0
        for q, mult in d_.items():
            if mult % 2:
                v |= 1 << labels.index(q)
        vecs.append(v)
    # span of the sums of an even number of the vectors = span of v_i + v_0
    gens = [v ^ vecs[0] for v in vecs[1:]]
    basis = []
    for v in gens:
        for w in basis:
            v = min(v, v ^ w)
        if v:
            basis.append(v)
    r = len(basis)
    allb = 0
    for w in basis:
        allb |= w
    bb_ = bin(allb).count('1')
    g = 1 + sp.Rational(2**r * (bb_ - 4), 4)
    total = 2**(len(points_by_line) - 1)
    return bb_, r, g, total // 2**r


def intersections(param, tvar, field_ext=None):
    """param: (a(t), b(t)) rational parametrisation of a curve of degree d (or homogeneous triple); returns for each
    cell line the dict {root: multiplicity} of the pulled-back form, with the point t = oo included."""
    Eh, Ah, Bh = param                                     # homogeneous polynomial triple in tvar
    deg = max(sp.Poly(q, tvar).degree() for q in param)
    res = []
    for (i, j) in CELLS:
        f = sp.Poly(sp.expand(Eh + i * Ah + j * Bh), tvar, extension=field_ext)
        d_ = {}
        if f.degree() < deg:
            d_['oo'] = deg - f.degree()
        for fac, mult in f.factor_list()[1]:
            for rt in sp.roots(fac, multiple=True):
                key = str(sp.nsimplify(sp.radsimp(rt)))
                d_[key] = d_.get(key, 0) + mult
        res.append(d_)
    return res


t = sp.symbols('t')
rt3 = sp.sqrt(3)
cases = [('line a = 0', (sp.Integer(1), sp.Integer(0) * t, t), None),
         ('line b = 0', (sp.Integer(1), t, sp.Integer(0) * t), None),
         ('line a - b = sqrt(3)', (sp.Integer(1), t, t - rt3), [rt3]),
         ('line a + b = sqrt(3)', (sp.Integer(1), t, rt3 - t), [rt3]),
         ('line a = b', (sp.Integer(1), t, t), None),
         # conic 4(a^2 - ab + b^2) = 3:  a = (2p - 1)/(2u), b = (p - 2)/(2u), u^2 = p^2 - p + 1; rational
         # parametrisation of u^2 = p^2 - p + 1 through (p, u) = (0, 1): p = (1 + 2t)/(1 - t^2)... computed below
         ]
out.append('5. preimages in V (b = number of branch points, r = rank, genus of each component, number of components):')
want = {'line a = 0': 0, 'line b = 0': 0}
for name, par, ext in cases:
    inter = intersections(par, t, ext)
    bb_, r, g, ncomp = genus_over(inter)
    out.append('   %s: b = %d, r = %d, genus %s, %d components' % (name, bb_, r, g, ncomp))
    if name in want:
        ok &= (g == want[name])
    else:
        ok &= (g >= 2)
# the two conics: parametrise u^2 = p^2 - sg p + 1 by lines through (p, u) = (0, 1): u = 1 + t p
for sg in (1, -1):
    pp = sp.cancel((2 * t + sg) / (1 - t**2))
    uu = sp.cancel(1 + t * pp)
    ok &= sp.simplify(uu**2 - (pp**2 - sg * pp + 1)) == 0
    aa, bb = sp.cancel((2 * pp - sg) / (2 * uu)), sp.cancel((sg * pp - 2) / (2 * uu))
    den_ = sp.lcm([sp.denom(aa), sp.denom(bb)])
    par = (sp.expand(den_), sp.expand(sp.cancel(aa * den_)), sp.expand(sp.cancel(bb * den_)))
    inter = intersections(par, t, [sp.sqrt(2), sp.sqrt(3), sp.sqrt(6), sp.I])
    bb_, r, g, ncomp = genus_over(inter)
    tang = sum(1 for d_ in inter if all(m_ % 2 == 0 for m_ in d_.values()))
    out.append('   conic 4(a^2 %s ab + b^2) = 3: tangent to %d of the nine lines; b = %d, r = %d, genus %s, %d components'
               % ('-' if sg == 1 else '+', tang, bb_, r, g, ncomp))
    ok &= (g >= 2)
# curves inside the branch locus: the cell lines themselves (grid points on 2, 3, 4 collinear triples)
for name, cell in (('cell line of (1,0) (a corner cell of the square)', (1, 0)),
                   ('cell line of (1,1) (an edge cell of the square)', (1, 1)),
                   ('cell line of (0,0) (the centre)', (0, 0))):
    i0, j0 = cell
    # parametrise the line E + i0 a + j0 b = 0
    if (i0, j0) == (0, 0):
        par = (sp.Integer(0) * t, sp.Integer(1) + 0 * t, t)
    elif j0 == 0:
        par = (-i0 * (sp.Integer(1) + 0 * t), sp.Integer(1) + 0 * t, t)          # E = -i0, a = 1, b = t
    else:
        par = (-i0 - j0 * t, sp.Integer(1) + 0 * t, t)                            # a = 1, b = t, E = -i0 - j0 t
    inter = []
    for (i, j) in CELLS:
        if (i, j) == cell:
            continue
        f = sp.Poly(sp.expand(par[0] + i * par[1] + j * par[2]), t)
        d_ = {}
        if f.degree() < 1:
            d_['oo'] = 1
        else:
            d_[str(sp.solve(f.as_expr(), t)[0])] = 1
        inter.append(d_)
    bb_, r, g, ncomp = genus_over(inter)
    out.append('   %s: b = %d, r = %d, genus %s, %d components' % (name, bb_, r, g, ncomp))
    ok &= (g >= 1)
print('\n'.join(out))
print('# matches' if ok else '# DIFFERS')
