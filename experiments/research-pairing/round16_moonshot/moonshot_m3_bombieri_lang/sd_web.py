"""Written by an AI model, not read by a person.

The unique symmetric 3-differential on the surface V of magic squares of squares (character: the four edge
cells), in the chart E = 1 with a = alpha/E, b = beta/E (cells 1 + i a + j b):

    omega_3 = W * sqrt((1 - a^2)(1 - b^2)) / ((1 - a^2)(1 - b^2)(1 - (a - b)^2)(1 - (a + b)^2)),
    W = (a db - b da)^3 - a db^3 + b da^3.

This script checks, exactly (sympy):
 1. that the tensor of sd_basis_m3_edges.txt (computed and verified by sd_exact.py) is this one up to a constant;
 2. which lines are leaves of the 3-web W = 0 (lines b = b0 + q s, a = a0 + p s);
 3. that with p = db/da and u = a p - b the function  I = (u^2 - 1) p^2 / (u^2 (p^2 - 1))  is constant along
    the solutions of W = 0 (a first integral): the leaves are the dual curves of the quartics
    p^2 (u^2 - 1) = C u^2 (p^2 - 1) of the dual plane (lines b = p a - u);
 4. the three directions of the web at a sample point are distinct (the web is a genuine 3-web);
 5. the order nu of omega_3 at the 256 nodes (through the eight triple points);
 6. the resultant of omega_3 and omega_4 (common directions of the two webs).
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/sd_web.py
Needs sympy.  A few seconds.
"""
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
X, Y, a, b, da, db, p, s = sp.symbols('X Y a b da db p s')
ok = True
out = []

# 1. comparison with the computed basis
line = (HERE / 'sd_basis_m3_edges.txt').read_text().splitlines()[1]
P = [sp.sympify(t.replace('^', '**')) for t in line.strip()[1:-1].split(', ')]
L = 1 + 3 * a + 5 * b
Xs, Ys = a / L, b / L
dX = sp.diff(Xs, a) * da + sp.diff(Xs, b) * db
dY = sp.diff(Ys, a) * da + sp.diff(Ys, b) * db
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
EDGES = [(1, 0), (-1, 0), (0, 1), (0, -1)]
den = 1
for (i, j) in CELLS:
    den *= (1 + (i - 3) * X + (j - 5) * Y) ** (2 if (i, j) in EDGES else 1)
num = sum(P[j] * dX**j * dY**(3 - j) for j in range(4))
# eta in the chart of sd_common (cells divided by L); the factor sqrt(prod of the edge lines) contributes
# sqrt((1-a^2)(1-b^2)) / L^2
eta = sp.together((num / den).subs({X: Xs, Y: Ys}) / L**2)
W = (a * db - b * da)**3 - a * db**3 + b * da**3
closed = W / ((1 - a**2) * (1 - b**2) * (1 - (a - b)**2) * (1 - (a + b)**2))
ratio = sp.simplify(eta / closed)
out.append('computed tensor / closed form = %s (a constant: %s)' % (ratio, ratio.is_number))
ok &= bool(ratio.is_number) and ratio != 0

# 2. linear leaves
a0, b0, pp, qq = sp.symbols('a0 b0 pp qq')
Wl = sp.expand(W.subs({a: a0 + pp * s, b: b0 + qq * s, da: pp, db: qq}))
co = sp.Poly(Wl, s).all_coeffs()
out.append('W on the line (a0 + pp s, b0 + qq s): %s' % [sp.factor(c) for c in co])
leaves = []
for (P_, Q_) in ((0, 1), (1, 0), (1, 1), (1, -1)):
    c0 = sp.factor(co[-1].subs({pp: P_, qq: Q_}))
    ok &= all(sp.expand(c.subs({pp: P_, qq: Q_})) == 0 for c in co[:-1])
    leaves.append('direction (%d,%d): constant term %s' % (P_, Q_, c0))
out += leaves
# other directions: the coefficient of s is pp*qq*(pp^2 - qq^2) up to sign
ok &= sp.expand(co[-2] - pp * qq * (pp - qq) * (pp + qq)) == 0 or sp.expand(co[-2] + pp * qq * (pp - qq) * (pp + qq)) == 0
out.append('so the linear leaves are a = 0, +-1; b = 0, +-1; a - b = 0, +-1; a + b = 0, +-1 (twelve lines: the '
           'eight lines of the cells other than the centre, and the four lines a = 0, b = 0, a = +-b)')

# 3. first integral
G = (a * p - b)**3 - a * p**3 + b
u = a * p - b
I = (u**2 - 1) * p**2 / (u**2 * (p**2 - 1))
pprime = -(sp.diff(G, a) + sp.diff(G, b) * p) / sp.diff(G, p)
dI = sp.together(sp.diff(I, a) + sp.diff(I, b) * p + sp.diff(I, p) * pprime)
numI = sp.numer(dI)
rem = sp.rem(sp.Poly(sp.expand(numI), p), sp.Poly(sp.expand(G), p))
out.append('d/da of I along solutions: numerator modulo the cubic G(a, b, p) is zero: %s' % (rem.is_zero))
ok &= bool(rem.is_zero)

# 4. three distinct directions at a sample point
disc = sp.discriminant(sp.Poly(G, p))
out.append('discriminant of G in p: %s' % sp.factor(disc))
ok &= disc.subs({a: 2, b: 5}) != 0

# 5. order at the eight triple points: omega_3^2 = W^2 (1-a^2)(1-b^2) / D^2 is a rational 6-tensor; if its
#    homogeneous degree at a triple point is d6, then nu(omega_3) = 4*(d6/2) + 9
e, c, de, dc, t = sp.symbols('e c de dc t')
Dfull = (1 - a**2) * (1 - b**2) * (1 - (a - b)**2) * (1 - (a + b)**2)
num6 = W**2 * (1 - a**2) * (1 - b**2)
den6 = Dfull**2


def degree_at(num, den_, coords, pt):
    x, y = coords
    n2 = sp.expand(num.subs({x: pt[0] + t * x, y: pt[1] + t * y}, simultaneous=True))
    d2 = sp.expand(den_.subs({x: pt[0] + t * x, y: pt[1] + t * y}, simultaneous=True))
    return min(m_[0] for m_ in sp.Poly(n2, t).monoms()) - min(m_[0] for m_ in sp.Poly(d2, t).monoms())


def chart(subs_, dsubs_):
    T_ = sp.together(num6.subs(dsubs_, simultaneous=True).subs(subs_, simultaneous=True)
                     / den6.subs(subs_, simultaneous=True))
    n_, d_ = sp.fraction(sp.cancel(T_))
    return sp.expand(n_), sp.expand(d_)


nus = [2 * degree_at(num6, den6, (a, b), pt) + 9 for pt in ((1, 0), (-1, 0), (0, 1), (0, -1))]
n2, d2 = chart({a: 1 / e, b: c / e}, {da: -de / e**2, db: dc / e - c * de / e**2})          # alpha = 1
nus += [2 * degree_at(n2, d2, (e, c), pt) + 9 for pt in ((0, 0), (0, 1), (0, -1))]
n3, d3 = chart({a: c / e, b: 1 / e}, {da: dc / e - c * de / e**2, db: -de / e**2})          # beta = 1
nus.append(2 * degree_at(n3, d3, (e, c), (0, 0)) + 9)
out.append('nu of omega_3 at the triple points (a,b) = (1,0), (-1,0), (0,1), (0,-1); (E:al:be) = (0:1:0), '
           '(0:1:1), (0:1:-1); (0:0:1): %s   (regular along the exceptional curves iff nu >= 3)' % nus)
ok &= (nus == [3, 3, 3, 3, 5, 1, 1, 5])

# 6. common directions with the web of omega_4
Qn = (a * db - b * da)**4 - a**2 * db**4 - b**2 * da**4 - 3 * (a**2 + b**2) * da**2 * db**2 \
    + 4 * a * b * da * db * (da**2 + db**2) + 3 * da**2 * db**2
R = sp.factor(sp.resultant(sp.Poly(W.subs({da: 1, db: p}), p), sp.Poly(Qn.subs({da: 1, db: p}), p)))
out.append('resultant in p of the numerators of omega_3 and omega_4: %s' % R)
ok &= sp.expand(R - 27 * a**2 * b**2 * (a**2 - 1) * (b**2 - 1) * ((a - b)**2 - 1)**2 * ((a + b)**2 - 1)**2) == 0
print('\n'.join(out))
print('# matches' if ok else '# DIFFERS')
