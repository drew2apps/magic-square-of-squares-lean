#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

proofs_check.py -- sympy verification of every displayed identity of M3_PROOFS.tex (round 17, Goal 3).

Run from the repository root:
    python3 -I experiments/research-pairing/round17_m3_proofs/proofs_check.py
Needs sympy only (no PARI, no Sage).  Deterministic; no random numbers; about one minute.
Each check prints one line "[ok]" or "[FAIL]" with the label of the displayed formula of the TeX file
it verifies.  The last line is "# matches" if every check passed, "# DIFFERS" otherwise.

What this script is: a second verification of identities that M3_PROOFS.tex proves or displays so that
they can be expanded by hand.  What it is not: a proof of Theorem M3-12 (the arguments are in the TeX
file), and it does not recompute the dimension counts of round 16 (uniqueness of omega_4 etc.).
"""
import itertools
import sys
from fractions import Fraction

import sympy as sp

OK = True
print("Written by an AI model, not read by a person.  Output of proofs_check.py (round17_m3_proofs).")


def check(label, cond):
    global OK
    cond = bool(cond)
    OK &= cond
    print(("[ok]   " if cond else "[FAIL] ") + label)


def zero(expr):
    return sp.expand(expr) == 0


a, b, da, db = sp.symbols('a b da db')
E, al, be = sp.symbols('E alpha beta')
dE, dal, dbe = sp.symbols('dE dalpha dbeta')
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]


def ell(c, x=(E, al, be)):
    return x[0] + c[0] * x[1] + c[1] * x[2]


# ---------------------------------------------------------------------------------------------------
print("== Section 1: set-up ==")
# collinear triples of cells <=> concurrent triples of cell lines
def det3(c1, c2, c3):
    return sp.Matrix([[1, c1[0], c1[1]], [1, c2[0], c2[1]], [1, c3[0], c3[1]]]).det()

triples = [t for t in itertools.combinations(CELLS, 3) if det3(*t) == 0]
check("(1.2) exactly 8 concurrent triples of cell lines", len(triples) == 8)
check("(1.2) in each triple the middle cell is the mean of the other two",
      all(any(2 * t[k][0] == t[(k + 1) % 3][0] + t[(k + 2) % 3][0] and
              2 * t[k][1] == t[(k + 1) % 3][1] + t[(k + 2) % 3][1] for k in range(3)) for t in triples))
quads = [q for q in itertools.combinations(CELLS, 4)
         if all(det3(*t) == 0 for t in itertools.combinations(q, 3))]
check("(1.2) no four cell lines concurrent", len(quads) == 0)
pairs_in_triples = {frozenset(p) for t in triples for p in itertools.combinations(t, 2)}
check("(1.2) 24 pairs of lines lie in a triple, 12 pairs do not", len(pairs_in_triples) == 24)


def meet(c1, c2):
    v = sp.Matrix([1, c1[0], c1[1]]).cross(sp.Matrix([1, c2[0], c2[1]]))
    v = list(v)
    k = next(x for x in v if x != 0)
    # normalise: first non-zero coordinate 1
    return tuple(sp.Rational(x, k) for x in v)


def cells_through(pt):
    return [c for c in CELLS if pt[0] + c[0] * pt[1] + c[1] * pt[2] == 0]

triple_pts = sorted({meet(t[0], t[1]) for t in triples})
double_pts = sorted({meet(*p) for p in itertools.combinations(CELLS, 2) if frozenset(p) not in pairs_in_triples})
check("(1.2) 8 triple points, 12 double points, 20 in all",
      len(triple_pts) == 8 and len(double_pts) == 12 and not set(triple_pts) & set(double_pts)
      and all(len(cells_through(p)) == 3 for p in triple_pts)
      and all(len(cells_through(p)) == 2 for p in double_pts))
exp_triple = {(0, 1, 0), (0, 0, 1), (0, 1, 1), (0, 1, -1), (1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1)}
check("(1.3) the triple points are (0:1:0),(0:0:1),(0:1:+-1) and (a,b)=(+-1,0),(0,+-1)",
      set(triple_pts) == {tuple(sp.Integer(x) for x in p) for p in exp_triple})
exp_double = {(1, s1, s2) for s1 in (1, -1) for s2 in (1, -1)} | \
             {(1, s1, 2 * s2) for s1 in (1, -1) for s2 in (1, -1)} | \
             {(1, 2 * s1, s2) for s1 in (1, -1) for s2 in (1, -1)}
check("(1.3) the double points are (a,b)=(+-1,+-1),(+-1,+-2),(+-2,+-1)",
      set(double_pts) == {tuple(sp.Integer(x) for x in p) for p in exp_double})


def kind(c):
    return {0: 'centre', 1: 'corner', 2: 'edge'}[abs(c[0]) + abs(c[1])]

cnt = {}
for c in CELLS:
    nt = sum(1 for p in triple_pts if c in cells_through(p))
    nd = sum(1 for p in double_pts if c in cells_through(p))
    cnt.setdefault(kind(c), set()).add((nt, nd))
check("(1.4) special points on a line: centre 4+0, corner 2+4, edge 3+2 (triple+double)",
      cnt == {'centre': {(4, 0)}, 'corner': {(2, 4)}, 'edge': {(3, 2)}})

# the group of order 8: signed permutations of (alpha, beta)
G8 = []
for perm in (0, 1):
    for s1 in (1, -1):
        for s2 in (1, -1):
            G8.append((perm, s1, s2))


def act_pt(g, pt):
    perm, s1, s2 = g
    x = (pt[0], s1 * pt[1], s2 * pt[2])
    if perm:
        x = (x[0], x[2], x[1])
    k = next(t for t in x if t != 0)
    return tuple(sp.Rational(t, k) for t in x)


def act_cell(g, c):
    perm, s1, s2 = g
    x = (s1 * c[0], s2 * c[1])
    return (x[1], x[0]) if perm else x


def orbits(items, act):
    left, out = set(items), []
    while left:
        x = next(iter(left))
        o = {act(g, x) for g in G8}
        out.append(o)
        left -= o
    return sorted(len(o) for o in out)

check("(1.5) orbits of the group of order 8: lines 1+4+4, triple points 2+2+4, double points 4+8",
      orbits(CELLS, act_cell) == [1, 4, 4] and orbits(triple_pts, act_pt) == [2, 2, 4]
      and orbits(double_pts, act_pt) == [4, 8])

# linear maps of the (a,b)-plane permuting the four affine triple points: exactly 8
sq = [(1, 0), (-1, 0), (0, 1), (0, -1)]
nmaps = 0
for i1 in sq:
    for i2 in sq:
        M = sp.Matrix([[i1[0], i2[0]], [i1[1], i2[1]]])
        if M.det() != 0 and {tuple(M * sp.Matrix(v)) for v in sq} == set(sq):
            nmaps += 1
check("(1.5) last step of the proof of Lemma 1.3: exactly 8 linear maps permute {(+-1,0),(0,+-1)}", nmaps == 8)


# (1.5), independent of the proof of Lemma 1.3: enumerate ALL projective symmetries of the arrangement.
# A symmetry acts on the coefficient vectors (1,i,j) of the cell forms by an invertible matrix N that
# permutes them up to scalars.  N is determined (up to a scalar) by the images of four vectors in general
# position; all 9*8*7*6 ordered choices of images are tried, with exact rational arithmetic.
def _det(m_):
    return (m_[0][0] * (m_[1][1] * m_[2][2] - m_[1][2] * m_[2][1])
            - m_[0][1] * (m_[1][0] * m_[2][2] - m_[1][2] * m_[2][0])
            + m_[0][2] * (m_[1][0] * m_[2][1] - m_[1][1] * m_[2][0]))


def _cols(vs):
    return [[Fraction(vs[k][r]) for k in range(3)] for r in range(3)]


def _solve(vs, rhs):
    """coefficients t with t0 vs[0] + t1 vs[1] + t2 vs[2] = rhs (Cramer)."""
    M_ = _cols(vs)
    d_ = _det(M_)
    out = []
    for k in range(3):
        Mk = [row[:] for row in M_]
        for r in range(3):
            Mk[r][k] = Fraction(rhs[r])
        out.append(_det(Mk) / d_)
    return out


def _inv(M_):
    d_ = _det(M_)
    cof = [[0] * 3 for _ in range(3)]
    for r in range(3):
        for k in range(3):
            minor = [[M_[x][y] for y in range(3) if y != k] for x in range(3) if x != r]
            cof[k][r] = (-1) ** (r + k) * (minor[0][0] * minor[1][1] - minor[0][1] * minor[1][0]) / d_
    return cof


def _mul(A1, B1):
    return [[sum(A1[r][t] * B1[t][k] for t in range(3)) for k in range(3)] for r in range(3)]

vec = {cl: (1, cl[0], cl[1]) for cl in CELLS}
base = [(0, 0), (1, 0), (0, 1), (1, 1)]
tb = _solve([vec[x] for x in base[:3]], vec[base[3]])
Vinv = _inv(_cols([vec[x] for x in base[:3]]))
symms = set()
for W4 in itertools.permutations(CELLS, 4):
    if any(det3(*t3) == 0 for t3 in itertools.combinations(W4, 3)):
        continue
    tw = _solve([vec[x] for x in W4[:3]], vec[W4[3]])
    Wm = _cols([vec[x] for x in W4[:3]])
    Dg = [[(tw[k] / tb[k]) if r == k else Fraction(0) for k in range(3)] for r in range(3)]
    N = _mul(_mul(Wm, Dg), Vinv)
    images = []
    for cl in CELLS:
        im = [sum(N[r][k] * vec[cl][k] for k in range(3)) for r in range(3)]
        if im[0] == 0:
            break
        im = tuple(x / im[0] for x in im)
        if im[1].denominator != 1 or im[2].denominator != 1 or (int(im[1]), int(im[2])) not in vec:
            break
        images.append((int(im[1]), int(im[2])))
    else:
        if len(set(images)) == 9:
            symms.add(tuple(images))
expected_perms = {tuple(act_cell(g, cl) for cl in CELLS) for g in G8}
check("(1.5) enumeration: the projective symmetries of the nine lines are exactly the 8 elements of G_8",
      symms == expected_perms and len(symms) == 8)

# ---------------------------------------------------------------------------------------------------
print("== Section 1: omega_4 ==")
u0 = a * db - b * da
Q = u0**4 - a**2 * db**4 - b**2 * da**4 - 3 * (a**2 + b**2) * da**2 * db**2 \
    + 4 * a * b * da * db * (da**2 + db**2) + 3 * da**2 * db**2
D = (1 - a**2) * (1 - b**2) * (1 - (a - b)**2) * (1 - (a + b)**2)
Qexp = a**2 * (a**2 - 1) * db**4 - 4 * a * b * (a**2 - 1) * da * db**3 \
    + 3 * (a**2 * b**2 + (a**2 - 1) * (b**2 - 1)) * da**2 * db**2 \
    - 4 * a * b * (b**2 - 1) * da**3 * db + b**2 * (b**2 - 1) * da**4
check("(1.7) expanded form of Q", zero(Q - Qexp))
check("(1.6) D is the product of the eight non-central cell forms at E=1",
      zero(D - sp.Mul(*[ell(c, (1, a, b)) for c in CELLS if c != (0, 0)])))

w0, w1, w2 = sp.symbols('w0 w1 w2')
Nt = E**2 * w0**4 - al**2 * w1**4 - be**2 * w2**4 - 3 * (al**2 + be**2) * w1**2 * w2**2 \
    - 4 * al * be * w1 * w2 * (w1**2 + w2**2) + 3 * E**2 * w1**2 * w2**2
cross = {w0: al * dbe - be * dal, w1: be * dE - E * dbe, w2: E * dal - al * dE}
Nh = Nt.subs(cross, simultaneous=True)
Dh = E**2 * sp.Mul(*[ell(c) for c in CELLS if c != (0, 0)])
check("(1.8) homogeneous numerator restricted to E=1 equals Q",
      zero(Nh.subs({E: 1, dE: 0, al: a, be: b, dal: da, dbe: db}, simultaneous=True) - Q))
lam, dlam = sp.symbols('lambda dlambda')
sc = {E: lam * E, al: lam * al, be: lam * be,
      dE: lam * dE + dlam * E, dal: lam * dal + dlam * al, dbe: lam * dbe + dlam * be}
check("(1.8) N~/(E^2 prod l) is invariant under x -> lambda(x) x (a rational tensor on P^2)",
      zero(Nh.subs(sc, simultaneous=True) - lam**10 * Nh) and
      zero(Dh.subs({E: lam * E, al: lam * al, be: lam * be}, simultaneous=True) - lam**10 * Dh))
# invariance under the group of order 8 (generators: swap, a -> -a)
swap = {a: b, b: a, da: db, db: da}
neg = {a: -a, da: -da}
check("(1.9) Q and D are invariant under (a,b)->(b,a) and (a,b)->(-a,b)",
      zero(Q.subs(swap, simultaneous=True) - Q) and zero(Q.subs(neg, simultaneous=True) - Q)
      and zero(D.subs(swap, simultaneous=True) - D) and zero(D.subs(neg, simultaneous=True) - D))

# ---------------------------------------------------------------------------------------------------
print("== Section 2: regularity criterion (general lemmas, tested on examples) ==")
z, h, zeta, zp, hp = sp.symbols('z h zeta zp hp')
dz, dh, dzeta, dzp, dhp = sp.symbols('dz dh dzeta dzp dhp')
x1, x2, dx1, dx2 = sp.symbols('xi1 xi2 dxi1 dxi2')


def to_chart1(tau):
    """xi1 = zeta, xi2 = zeta*h, z = zeta^2: tensor in (z,h; dz,dh)."""
    t = tau.subs({x1: zeta, x2: zeta * h, dx1: dzeta, dx2: h * dzeta + zeta * dh}, simultaneous=True)
    t = sp.expand(t.subs(dzeta, dz / (2 * zeta)))
    t = sp.expand(sp.simplify(t))
    return sp.expand(t.subs(zeta, sp.sqrt(z)))


def to_chart2(tau):
    """xi2 = zeta, xi1 = zeta*h', z' = zeta^2."""
    t = tau.subs({x2: zeta, x1: zeta * hp, dx2: dzeta, dx1: hp * dzeta + zeta * dhp}, simultaneous=True)
    t = sp.expand(t.subs(dzeta, dzp / (2 * zeta)))
    t = sp.expand(sp.simplify(t))
    return sp.expand(t.subs(zeta, sp.sqrt(zp)))

ce = (x1 * dx2 - x2 * dx1) * dx1**2
check("(2.12) counterexample, first chart: (xi1 dxi2 - xi2 dxi1) dxi1^2 = (1/4) dz^2 dh",
      zero(to_chart1(ce) - sp.Rational(1, 4) * dz**2 * dh))
check("(2.13) counterexample, second chart: = -(1/4)h'^2 dz'^2 dh' - z' h' dz' dh'^2 - z'^2 dh'^3",
      zero(to_chart2(ce) - (-sp.Rational(1, 4) * hp**2 * dzp**2 * dhp - zp * hp * dzp * dhp**2
                            - zp**2 * dhp**3)))
# (2.6): the two charts of the blow-up of the cone XZ = Y^2 in terms of xi
Xc, Yc, Zc = x1**2, x1 * x2, x2**2
z1, h1, z2, h2 = x1**2, x2 / x1, x2**2, x1 / x2
check("(2.6) (X,Y,Z) = (z, zh, zh^2) = (z'h'^2, z'h', z') with z=xi1^2, h=xi2/xi1, z'=xi2^2, h'=xi1/xi2; "
      "z'=zh^2, h'=1/h",
      all(sp.simplify(v_) == 0 for v_ in (Xc - z1, Yc - z1 * h1, Zc - z1 * h1**2, Xc - z2 * h2**2, Yc - z2 * h2,
                                          Zc - z2, z2 - z1 * h1**2, h2 - 1 / h1)))


def chart_coeffs(tau, mdeg, chart):
    """coefficients c_l(z,h) of dz^(m-l) dh^l of an iota-invariant tensor, without square roots:
    substitute, multiply by zeta^(2m), read off the even powers of zeta."""
    if chart == 1:
        t = tau.subs({x1: zeta, x2: zeta * h, dx1: dz / (2 * zeta), dx2: h * dz / (2 * zeta) + zeta * dh},
                     simultaneous=True)
    else:
        t = tau.subs({x2: zeta, x1: zeta * h, dx2: dz / (2 * zeta), dx1: h * dz / (2 * zeta) + zeta * dh},
                     simultaneous=True)
    t = sp.expand(sp.expand(t) * zeta**(2 * mdeg))
    pz = sp.Poly(t, zeta)
    out = 0
    for (ex,), cf in pz.terms():
        assert ex % 2 == 0
        out += cf * z**sp.Rational(ex - 2 * mdeg, 2)
    out = sp.expand(out)
    pd = sp.Poly(out * z**(2 * mdeg), dz, dh)   # coefficients are Laurent in z; shift to make them polynomial
    return [sp.expand(pd.coeff_monomial(dz**(mdeg - l) * dh**l) / z**(2 * mdeg)) for l in range(mdeg + 1)]


def generic_tensor(mdeg, degs, tag):
    """generic iota-invariant tensor of degree mdeg whose coefficients have homogeneous parts of the given
    degrees (all congruent to mdeg mod 2)."""
    gs_ = []
    for j in range(mdeg + 1):
        gj = 0
        for dg in degs:
            cs_ = sp.symbols(f'{tag}g{j}_{dg}_0:{dg + 1}')
            gj += sum(cs_[k] * x1**(dg - k) * x2**k for k in range(dg + 1))
        gs_.append(gj)
    return gs_

cases = [(2, (2,)), (3, (3,)), (4, (4,)), (5, (5,)), (3, (1,)), (4, (2,)), (5, (1,)), (2, (4,)), (3, (5,)),
         (3, (3, 5)), (3, (1, 3)), (4, (2, 4))]
ok210 = ok211 = ok211b = True
for ci, (mdeg, degs) in enumerate(cases):
    nu_ = min(degs)
    gs_ = generic_tensor(mdeg, degs, f'c{ci}')
    tau_ = sum(gs_[j] * dx1**(mdeg - j) * dx2**j for j in range(mdeg + 1))
    lead = [sum(t_ for t_ in sp.Add.make_args(sp.expand(g_)) if sp.Poly(t_, x1, x2).total_degree() == nu_)
            for g_ in gs_]
    Rt = sum(lead[j] * x1**(mdeg - j) * x2**j for j in range(mdeg + 1))
    for chart in (1, 2):
        cl_ = chart_coeffs(tau_, mdeg, chart)
        for l in range(mdeg + 1):
            if chart == 1:
                Tl = zeta**l * sum(sp.binomial(j, l) * h**(j - l)
                                   * gs_[j].subs({x1: zeta, x2: zeta * h}, simultaneous=True)
                                   for j in range(l, mdeg + 1))
            else:
                Tl = zeta**l * sum(sp.binomial(mdeg - j, l) * h**(mdeg - j - l)
                                   * gs_[j].subs({x1: zeta * h, x2: zeta}, simultaneous=True)
                                   for j in range(0, mdeg - l + 1))
            lhs = cl_[l].subs(z, zeta**2)
            ok210 &= sp.expand(sp.expand(lhs * (2 * zeta)**(mdeg - l)) - sp.expand(Tl)) == 0
            Gt = sp.expand(cl_[l] * 2**(mdeg - l) * z**(-(l + sp.Rational(nu_ - mdeg, 2))))
            ok211 &= Gt.is_polynomial(z, h)
            if l == 0:
                target = Rt.subs({x1: 1, x2: h}) if chart == 1 else Rt.subs({x1: h, x2: 1})
                ok211b &= sp.expand(Gt.subs(z, 0) - target) == 0
check("(2.10) chart formulas c_l = T_l/(2 zeta)^(m-l), both charts, generic coefficients, "
      f"{len(cases)} cases (m,degrees) = {cases}", ok210)
check("(2.11) c_l = 2^(l-m) z^(l+(nu-m)/2) G~_l with G~_l polynomial in (z,h), both charts, same cases", ok211)
check("(2.11) G~_0(0,h) = R_tau(1,h) (first chart) and R_tau(h',1) (second chart), same cases", ok211b)
check("(2.26) (xi1 dxi2 - xi2 dxi1) dxi1^4 (m=5, nu=1, R=0) = dz^4 dh/(16 z): pole of order 1",
      sp.expand(sum(cf_ * dz**(5 - l) * dh**l for l, cf_ in
                    enumerate(chart_coeffs((x1 * dx2 - x2 * dx1) * dx1**4, 5, 1))) - dz**4 * dh / (16 * z)) == 0)
m = 3
gs = []
syms = []
for j in range(m + 1):
    cs = sp.symbols(f'g{j}_0:4')
    syms += cs
    gs.append(sum(cs[k] * x1**(3 - k) * x2**k for k in range(4)))
tau = sum(gs[j] * dx1**(m - j) * dx2**j for j in range(m + 1))
t1 = to_chart1(tau)
pred = 0
for l in range(m + 1):
    Tl = zeta**l * sum(sp.binomial(j, l) * h**(j - l) * gs[j].subs({x1: zeta, x2: zeta * h}, simultaneous=True)
                       for j in range(l, m + 1))
    pred += Tl / (2 * zeta)**(m - l) * dz**(m - l) * dh**l
pred = sp.expand(sp.expand(sp.simplify(sp.expand(pred))).subs(zeta, sp.sqrt(z)))
check("(2.10) again with the square-root routine: m = 3, generic coefficients of degree 3", zero(t1 - pred))
P1 = sp.Poly(t1, dz, dh)
check("(2.11) again: for nu = m = 3 the coefficient of dz^(m-l) dh^l is a polynomial divisible by z^l",
      all(sp.cancel(cf / z**mon[1]).is_polynomial(z, h) for mon, cf in P1.terms()))
# and a term with nu = 1 < m = 3 whose radial contraction is not 0 has a pole: xi1 dxi1^3
check("(2.14) xi1 dxi1^3 (nu = 1, m = 3, radial contraction xi1^4 != 0) = dz^3/(8 z): a pole",
      zero(to_chart1(x1 * dx1**3) - dz**3 / (8 * z)))

# ---------------------------------------------------------------------------------------------------
print("== Section 2: omega_4 along the lines ==")
check("(2.15) Q at a=1 equals da^2 [3 b^2 db^2 + 4 b (1-b^2) da db + b^2 (b^2-1) da^2]",
      zero(Q.subs(a, 1) - da**2 * (3 * b**2 * db**2 + 4 * b * (1 - b**2) * da * db
                                 + b**2 * (b**2 - 1) * da**2)))
dl = sp.symbols('dl')
Qedge = Q.subs({b: 1 - a, db: -da - dl}, simultaneous=True)
Redge = 6 * a * (a - 1) * da**2 + 4 * a * (a**2 - 1) * da * dl + a**2 * (a**2 - 1) * dl**2
check("(2.16) Q at b=1-a, db=-da-dl equals dl^2 [6a(a-1) da^2 + 4a(a^2-1) da dl + a^2(a^2-1) dl^2]",
      zero(Qedge - dl**2 * Redge))
pe = sp.Poly(sp.expand(Qedge), da, dl)
step2 = {(4, 0): 1 - a**2 - (1 - a)**2 - 3 * (2 * a**2 - 2 * a + 1) - 8 * a * (1 - a) + 3,
         (3, 1): 4 * a - 4 * a**2 - 6 * (2 * a**2 - 2 * a + 1) - 16 * a * (1 - a) + 6,
         (2, 2): 6 * a**2 - 6 * a**2 - 3 * (2 * a**2 - 2 * a + 1) - 12 * a * (1 - a) + 3,
         (1, 3): 4 * a**3 - 4 * a**2 - 4 * a * (1 - a), (0, 4): a**4 - a**2}
check("(2.16) the five unsimplified coefficients displayed in Step 2",
      all(zero(pe.coeff_monomial(da**i_ * dl**j_) - v_) for (i_, j_), v_ in step2.items()))
e, c, de, dc = sp.symbols('e c de dc')
theta = e * dc - c * de
Qp = e**2 * dc**4 - theta**4 - c**2 * de**4 - 3 * (1 + c**2) * de**2 * theta**2 \
    - 4 * c * de * theta * (de**2 + theta**2) + 3 * e**2 * de**2 * theta**2
Dp = (e**2 - 1) * (e**2 - c**2) * (e**2 - (1 - c)**2) * (e**2 - (1 + c)**2)
inf = {a: 1 / e, b: c / e, da: -de / e**2, db: (e * dc - c * de) / e**2}
check("(2.17) chart alpha=1: Q = Q'/e^10 and D = D'/e^8, so omega_4 = Q'/(e^2 D')",
      sp.simplify(Q.subs(inf, simultaneous=True) * e**10 - Qp) == 0 and
      sp.simplify(D.subs(inf, simultaneous=True) * e**8 - Dp) == 0)
check("(2.17) Q' is the homogeneous numerator at (E,alpha,beta)=(e,1,c)",
      zero(Nh.subs({E: e, al: 1, be: c, dE: de, dal: 0, dbe: dc}, simultaneous=True) - Qp))
Qpexp = e**2 * (1 - e**2) * dc**4 + 3 * e**2 * (c**2 + e**2 - 1) * de**2 * dc**2 \
    + 2 * e * c * (1 - c**2 - 3 * e**2) * de**3 * dc + 3 * e**2 * c**2 * de**4
check("(2.18) Q' = e^2(1-e^2)dc^4 + 3e^2(c^2+e^2-1)de^2dc^2 + 2ec(1-c^2-3e^2)de^3dc + 3e^2c^2 de^4",
      zero(Qp - Qpexp))
pq = sp.Poly(sp.expand(Qp), de, dc)
step4 = {(0, 4): e**2 - e**4, (1, 3): 4 * e**3 * c - 4 * e**3 * c,
         (2, 2): -6 * e**2 * c**2 - 3 * (1 + c**2) * e**2 + 12 * e**2 * c**2 + 3 * e**4,
         (3, 1): 4 * e * c**3 + 6 * (1 + c**2) * e * c - 4 * e * c - 12 * e * c**3 - 6 * e**3 * c,
         (4, 0): -c**4 - c**2 - 3 * (1 + c**2) * c**2 + 4 * c**2 + 4 * c**4 + 3 * e**2 * c**2}
check("(2.18) the five unsimplified coefficients displayed in Step 4",
      all(zero(pq.coeff_monomial(de**i_ * dc**j_) - v_) for (i_, j_), v_ in step4.items()))
w_, dw_ = sp.symbols('w_r dw_r')
pb = sp.cancel(sp.together((Qp / (e**2 * Dp)).subs({e: w_**2, de: 2 * w_ * dw_}, simultaneous=True)))
nb_, db_ = sp.fraction(pb)
check("(2.19) pull back by e = w^2 (de = 2w dw), then w = 0, dw = 0: dc^4/(c^2 (c^2-1)^2)",
      sp.expand(db_).subs(w_, 0) != 0 and
      sp.simplify(pb.subs(dw_, 0).subs(w_, 0) - dc**4 / (c**2 * (c**2 - 1)**2)) == 0)


def order_at(expr, pt, vars2, diffs):
    """minimum over the coefficients (w.r.t. the differentials) of the order of vanishing at pt."""
    s = sp.symbols('s_')
    sub = {vars2[0]: pt[0] + s * vars2[0], vars2[1]: pt[1] + s * vars2[1]}
    best = None
    coeffs = [cf for _, cf in sp.Poly(sp.expand(expr), *diffs).terms()] if diffs else [expr]
    for cf in coeffs:
        p = sp.Poly(sp.expand(cf.subs(sub, simultaneous=True)), s)
        o = min(mon[0] for mon in p.monoms())
        best = o if best is None else min(best, o)
    return best

check("(2.20) kappa: Q vanishes to order exactly 1 at (a,b)=(1,0) (and 0 at a general point)",
      order_at(Q, (1, 0), (a, b), (da, db)) == 1 and order_at(Q, (3, 5), (a, b), (da, db)) == 0)
check("(2.20) d: D vanishes to order 3 at (1,0)", order_at(D, (1, 0), (a, b), ()) == 3)
check("(2.21) kappa: Q' vanishes to order exactly 2 at (e,c)=(0,0) and at (0,1)",
      order_at(Qp, (0, 0), (e, c), (de, dc)) == 2 and order_at(Qp, (0, 1), (e, c), (de, dc)) == 2)
check("(2.21) d: e^2 D' vanishes to order 4 at (0,0) and at (0,1)",
      order_at(e**2 * Dp, (0, 0), (e, c), ()) == 4 and order_at(e**2 * Dp, (0, 1), (e, c), ()) == 4)
check("(2.25) the tensor Q vanishes at all four affine triple points and at no double point",
      all(order_at(Q, p, (a, b), (da, db)) == 1 for p in [(1, 0), (-1, 0), (0, 1), (0, -1)]) and
      all(order_at(Q, (p[1], p[2]), (a, b), (da, db)) == 0 for p in double_pts))

# ---------------------------------------------------------------------------------------------------
print("== Section 2: direct pull-backs of omega_4 (cross-checks of the criterion, not used by the proof) ==")
w, s, dw, ds = sp.symbols('w s dw ds')


def coeff_orders(tensor, var, diffs, deg=4):
    """orders in var of the coefficients of diffs[0]^(deg-k) diffs[1]^k, k = 0..deg (None if 0)."""
    num, den = sp.fraction(sp.together(tensor))
    num = sp.Poly(sp.expand(num), *diffs)
    dord = sp.Poly(sp.expand(den), var).monoms()[-1][0]  # lowest power of var in den
    out = []
    for k in range(deg + 1):
        cf = num.coeff_monomial(diffs[0]**(deg - k) * diffs[1]**k)
        if cf == 0:
            out.append(None)
        else:
            out.append(sp.Poly(cf, var).monoms()[-1][0] - dord)
    return out

om = Q / D
o_corner = coeff_orders(om.subs({a: 1 - w**2, b: s, da: -2 * w * dw, db: ds}, simultaneous=True), w, (dw, ds))
o_edge = coeff_orders(om.subs({a: s, b: 1 - s - w**2, da: ds, db: -ds - 2 * w * dw}, simultaneous=True),
                      w, (dw, ds))
omp = Qp / (e**2 * Dp)
o_centre = coeff_orders(omp.subs({e: w**2, c: s, de: 2 * w * dw, dc: ds}, simultaneous=True), w, (dw, ds))
print("       orders in w of the coefficients of dw^(4-k) ds^k, k=0..4: corner", o_corner, "edge", o_edge,
      "centre", o_centre)
check("(2.22) pull-back by l = w^2 has no pole along a corner line, an edge line, the centre line",
      all(o is None or o >= 0 for o in o_corner + o_edge + o_centre))
w1_, w2_, dw1, dw2 = sp.symbols('w1_ w2_ dw1 dw2')
# double points (1,1): lines 1-a, 1-b ; (1,2): lines 1-a, 1+a-b
t11 = om.subs({a: 1 - w1_**2, b: 1 - w2_**2, da: -2 * w1_ * dw1, db: -2 * w2_ * dw2}, simultaneous=True)
t12 = om.subs({a: 1 - w1_**2, b: 2 - w1_**2 - w2_**2, da: -2 * w1_ * dw1,
               db: -2 * w1_ * dw1 - 2 * w2_ * dw2}, simultaneous=True)
okd = True
for t in (t11, t12):
    num, den = sp.fraction(sp.cancel(sp.together(t)))
    okd &= sp.expand(den).subs({w1_: 0, w2_: 0}) != 0
check("(2.23) pull-back at the double points (1,1) and (1,2) (w1^2, w2^2 = the two lines) is regular", okd)

# triple points, both charts of the blow-up of the node y_m^2 = (y_1^2 + y_2^2)/2,
# y_1 = xi1^2 - xi2^2 - 2 xi1 xi2, y_2 = xi1^2 - xi2^2 + 2 xi1 xi2, y_m = xi1^2 + xi2^2
check("(2.5) y_1^2 + y_2^2 = 2 y_m^2 for the three quadratic forms",
      zero((x1**2 - x2**2 - 2 * x1 * x2)**2 + (x1**2 - x2**2 + 2 * x1 * x2)**2 - 2 * (x1**2 + x2**2)**2))


def node_orders(tensor_AB, chart):
    """tensor_AB: omega_4 as an expression in A, B, dA, dB (A, B the outer lines).  Returns the orders in
    z of the coefficients of dz^(4-l) dh^l, l = 0..4, in chart 1 or 2."""
    A_, B_, dA_, dB_ = sp.symbols('A_ B_ dA_ dB_')
    if chart == 1:
        q1, q2 = 1 - h**2 - 2 * h, 1 - h**2 + 2 * h
    else:
        q1, q2 = h**2 - 1 - 2 * h, h**2 - 1 + 2 * h
    Az, Bz = z**2 * q1**2, z**2 * q2**2
    sub = {A_: Az, B_: Bz,
           dA_: sp.diff(Az, z) * dz + sp.diff(Az, h) * dh, dB_: sp.diff(Bz, z) * dz + sp.diff(Bz, h) * dh}
    t = sp.cancel(sp.together(tensor_AB.subs(sub, simultaneous=True)))
    num, den = sp.fraction(t)
    d0 = sp.expand(sp.expand(den).subs(z, 0))
    reg = d0.is_number and d0 != 0          # a non-zero constant: no zero at any point h of the line z = 0
    pn = sp.Poly(sp.expand(num), dz, dh)
    ords = []
    for l in range(5):
        cf = pn.coeff_monomial(dz**(4 - l) * dh**l)
        ords.append(None if cf == 0 else sp.Poly(cf, z).monoms()[-1][0])
    return reg, ords

A_, B_, dA_, dB_ = sp.symbols('A_ B_ dA_ dB_')
# (1,0): A = 1-a-b, B = 1-a+b  => a = 1-(A+B)/2, b = (B-A)/2
tA = om.subs({a: 1 - (A_ + B_) / 2, b: (B_ - A_) / 2, da: -(dA_ + dB_) / 2, db: (dB_ - dA_) / 2},
             simultaneous=True)
# (0:1:0): A = e-c, B = e+c  => e = (A+B)/2, c = (B-A)/2
tB = omp.subs({e: (A_ + B_) / 2, c: (B_ - A_) / 2, de: (dA_ + dB_) / 2, dc: (dB_ - dA_) / 2},
              simultaneous=True)
# (0:1:1): A = e+1-c, B = e-1+c => e = (A+B)/2, c = 1+(B-A)/2
tC = omp.subs({e: (A_ + B_) / 2, c: 1 + (B_ - A_) / 2, de: (dA_ + dB_) / 2, dc: (dB_ - dA_) / 2},
              simultaneous=True)
res = []
for name, t in (("(1,0)", tA), ("(0:1:0)", tB), ("(0:1:1)", tC)):
    for chart in (1, 2):
        reg, ords = node_orders(t, chart)
        res.append((reg, ords))
        print(f"       triple point {name}, chart {chart}: regular along z=0: {reg}; orders in z of the "
              f"coefficients of dz^(4-l) dh^l: {ords}")
check("(2.24) omega_4 at one triple point of each orbit, both charts: the reduced denominator is a non-zero"
      " constant on the whole line z=0 (regular at every point of it), orders exactly 0,1,2,3,4",
      all(r and o == [0, 1, 2, 3, 4] for r, o in res))


def nu_of(tensor_AB):
    """Phi^* of a tensor in (A,B) to the xi-plane, A = y1^2, B = y2^2; returns (holomorphic at 0?, nu)."""
    y1 = x1**2 - x2**2 - 2 * x1 * x2
    y2 = x1**2 - x2**2 + 2 * x1 * x2
    Ax, Bx = y1**2, y2**2
    sub = {A_: Ax, B_: Bx, dA_: sp.diff(Ax, x1) * dx1 + sp.diff(Ax, x2) * dx2,
           dB_: sp.diff(Bx, x1) * dx1 + sp.diff(Bx, x2) * dx2}
    t = sp.cancel(sp.together(tensor_AB.subs(sub, simultaneous=True)))
    num, den = sp.fraction(t)
    hol = sp.expand(den).subs({x1: 0, x2: 0}) != 0
    nu_ = min(sum(mon) for _, cf in sp.Poly(sp.expand(num), dx1, dx2).terms()
              for mon in sp.Poly(cf, x1, x2).monoms())
    return hol, nu_

nus = [nu_of(t) for t in (tA, tB, tC)]
ctrl = nu_of(tA * (A_ + B_) / 2)      # omega_4 * (1-a) at (1,0): kappa = 2, d = 3, bound 4(2-3)+12 = 8
print("       (holomorphic at xi=0, nu) of Phi^* omega_4 at (1,0), (0:1:0), (0:1:1):", nus,
      "; control omega_4*(1-a) at (1,0):", ctrl)
check("(2.7) instances: Phi^* omega_4 is holomorphic at 0 with nu = 4 >= 4(kappa-d)+3m = 4 at the three points"
      " ((kappa,d) = (1,3),(2,4),(2,4)); control omega_4*(1-a): nu = 8 >= 8",
      all(hol and n_ == 4 for hol, n_ in nus) and ctrl == (True, 8))

# ---------------------------------------------------------------------------------------------------
print("== Section 4: the web ==")
p, u = sp.symbols('p u')
F = Q.subs({b: a * p - u, da: 1, db: p}, simultaneous=True)
check("(4.2) Q(a, ap-u; 1, p) = 2apu(p^2-1) + (u^2-1)(u^2-3p^2)",
      zero(F - (2 * a * p * u * (p**2 - 1) + (u**2 - 1) * (u**2 - 3 * p**2))))
C = p * (p**2 - u**2) / (u**2 - 1)
check("(4.3) C_p = (3p^2-u^2)/(u^2-1), C_u = -2pu(p^2-1)/(u^2-1)^2",
      sp.simplify(sp.diff(C, p) - (3 * p**2 - u**2) / (u**2 - 1)) == 0 and
      sp.simplify(sp.diff(C, u) + 2 * p * u * (p**2 - 1) / (u**2 - 1)**2) == 0)
check("(4.4) C_p + a C_u = -Q(a, ap-u; 1, p)/(u^2-1)^2",
      sp.simplify(sp.diff(C, p) + a * sp.diff(C, u) + F / (u**2 - 1)**2) == 0)
check("(4.5) on a vertical line a = a0: Q(a0, b; 0, 1) = a0^2 (a0^2 - 1)",
      zero(Q.subs({da: 0, db: 1}) - a**2 * (a**2 - 1)))
# linear leaves b = p0 a - u0
p0, u0s = sp.symbols('p0 u0')
sols = sp.solve([p0 * u0s * (p0**2 - 1), (u0s**2 - 1) * (u0s**2 - 3 * p0**2)], [p0, u0s], dict=True)
got = {(sp.nsimplify(d[p0]), sp.nsimplify(d[u0s])) for d in sols}
r3 = sp.sqrt(3)
exp_lines = {(0, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1),
             (1, r3), (1, -r3), (-1, r3), (-1, -r3)}
check("(4.6) non-vertical linear leaves (p0,u0): b=0, b=+-1, b=+-a+-1, b=+-a+-sqrt3 (11 lines)",
      got == {(sp.Integer(x) if x in (0, 1, -1) else x, sp.Integer(y) if y in (0, 1, -1) else y)
              for x, y in exp_lines})
# the pencil
cc, ww = sp.symbols('c_ w_')
Fh = p**3 + cc * ww**3 - u**2 * (p + cc * ww)
check("(4.7) F_c(p,u,1) = p(p^2-u^2) - c(u^2-1), i.e. F_c = 0 <=> C(p,u) = c where u^2 != 1",
      zero(Fh.subs(ww, 1) - (p * (p**2 - u**2) - cc * (u**2 - 1))) and
      sp.simplify(Fh.subs(ww, 1) / (u**2 - 1) - (C - cc)) == 0)
check("(4.8) partial derivatives of F_c = p^3 + c w^3 - u^2 (p + c w)",
      zero(sp.diff(Fh, u) + 2 * u * (p + cc * ww)) and zero(sp.diff(Fh, p) - (3 * p**2 - u**2))
      and zero(sp.diff(Fh, ww) - cc * (3 * ww**2 - u**2)))
# singular members: Groebner elimination in the three affine charts
sing = set()
for chart in ({ww: 1}, {p: 1}, {u: 1}):
    eqs = [sp.diff(Fh, v).subs(chart) for v in (p, u, ww)] + [Fh.subs(chart)]
    gens = [v for v in (p, u, ww) if v not in chart] + [cc]
    G = sp.groebner(eqs, *gens, order='lex')
    elim = [g for g in G.exprs if g.free_symbols <= {cc}]
    for g in elim:
        sing |= set(sp.roots(sp.Poly(g, cc)).keys())
    if not elim:
        sing.add('all')
check("(4.9) the members with a singular point, c finite: exactly c in {0, 1, -1}", sing == {0, 1, -1})
Finf = ww * (ww**2 - u**2)
check("(4.9) the member c = infinity is w(w-u)(w+u); c = 0 is p(p-u)(p+u)",
      zero(Finf - ww * (ww - u) * (ww + u)) and zero(Fh.subs(cc, 0) - p * (p - u) * (p + u)))
check("(4.10) c = 1: F = (p+w)(p^2 - pw + w^2 - u^2);  c = -1: F = (p-w)(p^2 + pw + w^2 - u^2)",
      zero(Fh.subs(cc, 1) - (p + ww) * (p**2 - p * ww + ww**2 - u**2)) and
      zero(Fh.subs(cc, -1) - (p - ww) * (p**2 + p * ww + ww**2 - u**2)))
for cv in (2, sp.Rational(1, 3), sp.I, -5):
    eqs = [sp.diff(Fh, v).subs(cc, cv) for v in (p, u, ww)]
    G = sp.groebner(eqs + [1 - sp.Symbol('t_') * (p + u + 2 * ww)], p, u, ww, sp.Symbol('t_'), order='lex')
    OK_ = G.exprs == [1]
    check(f"(4.9) control: the member c = {cv} has no singular point off p+u+2w=0", OK_)
# base points
base = {(-i, 1, j) for (i, j) in CELLS}
check("(4.11) the nine points [-i:1:j] dual to the cell lines lie on every member",
      all(zero(Fh.subs({p: P_[0], u: P_[1], ww: P_[2]})) for P_ in base))
# duals of the two conics
for cv, sign in ((1, -1), (-1, 1)):
    M = sp.Matrix([[-1, 0, sp.Rational(cv, 2)], [0, 1, 0], [sp.Rational(cv, 2), 0, -1]])  # in (p,u,w)
    conic = (sp.Matrix([[p, u, ww]]) * M * sp.Matrix([p, u, ww]))[0]
    okc = zero(conic - (u**2 - p**2 + cv * p * ww - ww**2))
    L = sp.Matrix([[al, -E, -be]])  # the point (E:al:be) as a line in the dual plane: p al - u E - w be = 0
    dual = sp.expand((L * M.inv() * L.T)[0])
    okc &= zero(dual - (E**2 - sp.Rational(4, 3) * (al**2 - cv * al * be + be**2)))
    check(f"(4.12) dual of the conic u^2 = p^2 - ({cv}) p w + w^2 is 3E^2 = 4(alpha^2 - ({cv}) alpha beta + beta^2)",
          okc)
# Gamma_+ rational parametrisation and Q = 0 on it (cross-check; not used by the proof)
mm = sp.symbols('m_')
par = {a: (2 * mm**2 - 2 * mm - 1) / (2 * (mm**2 - mm + 1)), b: (mm**2 - 4 * mm + 1) / (2 * (mm**2 - mm + 1))}
check("(5.6) parametrisation of Gamma_+ : 4(a^2 - ab + b^2) = 3",
      sp.simplify((4 * (a**2 - a * b + b**2) - 3).subs(par)) == 0)
nn = sp.symbols('n_')
Ef, alf, bef = 2 * (mm**2 - mm * nn + nn**2), 2 * mm**2 - 2 * mm * nn - nn**2, mm**2 - 4 * mm * nn + nn**2
check("(5.6) hand expansion: alpha+beta = 3m(m-2n), alpha-beta = m^2+2mn-2n^2, "
      "9m^2(m-2n)^2 + 3(m^2+2mn-2n^2)^2 = 12(m^2-mn+n^2)^2 = 3E^2 = 4(alpha^2-alpha beta+beta^2)",
      zero(alf + bef - 3 * mm * (mm - 2 * nn)) and zero(alf - bef - (mm**2 + 2 * mm * nn - 2 * nn**2)) and
      zero(9 * mm**2 * (mm - 2 * nn)**2 + 3 * (mm**2 + 2 * mm * nn - 2 * nn**2)**2 - 3 * Ef**2) and
      zero(4 * (alf**2 - alf * bef + bef**2) - 3 * Ef**2))
check("(5.6) the three quadratics have no common zero on P^1 (alpha = E - 3n^2; gcd = 1, also at n = 0)",
      zero(alf - (Ef - 3 * nn**2)) and
      sp.gcd(sp.gcd(Ef.subs(nn, 1), alf.subs(nn, 1)), bef.subs(nn, 1)) == 1 and
      sp.gcd(sp.gcd(Ef.subs(mm, 1), alf.subs(mm, 1)), bef.subs(mm, 1)) == 1)
check("(5.6) the map has degree 1: m/n = (b - 1/2)/(a - 1) on its image (projection from (1,1/2))",
      sp.simplify(((bef / Ef - sp.Rational(1, 2)) / (alf / Ef - 1)) - mm / nn) == 0)
Qon = Q.subs({a: par[a], b: par[b], da: sp.diff(par[a], mm), db: sp.diff(par[b], mm)}, simultaneous=True)
check("(4.13) cross-check: Q(gamma; gamma') = 0 on Gamma_+ and on Gamma_- (they are leaves)",
      sp.simplify(Qon) == 0 and
      sp.simplify(Q.subs({a: par[a], b: -par[b], da: sp.diff(par[a], mm), db: -sp.diff(par[b], mm)},
                         simultaneous=True)) == 0)
check("(4.13) cross-check: Q = 0 on the four lines a +- b = +- sqrt 3",
      all(sp.simplify(F.subs({p: pv, u: uv})) == 0 for pv in (1, -1) for uv in (r3, -r3)))


# two consistency statements of the packet (computed only; not used by the proof)
coeffs = [cf for _, cf in sp.Poly(Qexp, da, db).terms()]
Gv = sp.groebner(coeffs, a, b, order='lex')
pts = sp.solve(Gv.exprs, [a, b], dict=True)
check("(2.25) computed: the five coefficients of Q vanish together exactly at (a,b)=(+-1,0),(0,+-1)",
      {(d[a], d[b]) for d in pts} == {(1, 0), (-1, 0), (0, 1), (0, -1)})
Tq = (a**2 - b**2)**2 + 2 * (a**2 + b**2) - 3
check("(4.14) computed: disc_p Q(a,b;1,p) = -432 a^2 b^2 D T, T = (a^2-b^2)^2 + 2(a^2+b^2) - 3",
      zero(sp.discriminant(Q.subs({da: 1, db: p}), p) + 432 * a**2 * b**2 * D * Tq))

# ---------------------------------------------------------------------------------------------------
print("== Section 5: genera ==")


def rank_f2(vectors):
    rows = [list(v) for v in vectors]
    r = 0
    ncol = len(rows[0]) if rows else 0
    for col in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][col] % 2), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][col] % 2:
                rows[i] = [(x + y) % 2 for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def data(forms):
    """forms: binary forms in (S,T) (sympy expressions), none identically 0.  Returns (b, r, genus,
    log2 of the number of components) for the cover y_c^2 = form_c / form_0."""
    S, T = sp.symbols('S T')
    n = len(forms)
    # all linear factors over the splitting field
    pts = {}
    for k, f in enumerate(forms):
        f = sp.expand(f)
        dT = sp.Poly(f, S, T).total_degree() - sp.Poly(f.subs(T, 1), S).degree()
        if dT:
            pts.setdefault('inf', [0] * n)[k] = dT
        for root, mult in sp.roots(sp.Poly(f.subs(T, 1), S)).items():
            key = sp.nsimplify(sp.simplify(root))
            pts.setdefault(key, [0] * n)[k] = mult
    vecs = [[x % 2 for x in v] for v in pts.values()]
    vecs = [v for v in vecs if any(v)]
    bb = len(vecs)
    r_full = rank_f2(vecs)
    r_q = rank_f2(vecs + [[1] * n]) - 1
    g = 1 + sp.Rational(2**r_q, 4) * (bb - 4)
    return bb, r_q, g, (n - 1) - r_q, pts

S, T = sp.symbols('S T')
tab = {}
# alpha = 0: (E:al:be) = (T:0:S)
tab['alpha=0'] = data([ell(cl, (T, 0, S)) for cl in CELLS])
tab['beta=0'] = data([ell(cl, (T, S, 0)) for cl in CELLS])
for s1 in (1, -1):
    for s2 in (1, -1):
        # a + s1 b = s2 sqrt3 : (E:al:be) = (T : S : s1 (s2 sqrt3 T - S))
        tab[f'a+({s1})b=({s2})sqrt3'] = data([ell(cl, (T, S, s1 * (s2 * r3 * T - S))) for cl in CELLS])
conic = (2 * (S**2 - S * T + T**2), 2 * S**2 - 2 * S * T - T**2, S**2 - 4 * S * T + T**2)
tab['Gamma_+'] = data([ell(cl, conic) for cl in CELLS])
tab['Gamma_-'] = data([ell(cl, (conic[0], conic[1], -conic[2])) for cl in CELLS])
# cell lines: the other eight forms on the line
tab['centre'] = data([ell(cl, (0, S, T)) for cl in CELLS if cl != (0, 0)])
tab['corner'] = data([ell(cl, (-S, S, T)) for cl in CELLS if cl != (1, 0)])
tab['edge'] = data([ell(cl, (-S - T, S, T)) for cl in CELLS if cl != (1, 1)])
for k, v in tab.items():
    print(f"       {k:22s} b = {v[0]}, r = {v[1]}, genus = {v[2]}, components = {2**v[3]}")
expect = {'alpha=0': (3, 2, 0, 64), 'beta=0': (3, 2, 0, 64), 'Gamma_+': (6, 3, 5, 32), 'Gamma_-': (6, 3, 5, 32),
          'centre': (4, 3, 1, 16), 'corner': (6, 5, 17, 4), 'edge': (5, 4, 5, 8)}
for s1 in (1, -1):
    for s2 in (1, -1):
        expect[f'a+({s1})b=({s2})sqrt3'] = (7, 6, 49, 4)
check("(5.5) Tables 1-3: (b, r, genus, components) for the nine cell lines (one per orbit), the six other "
      "lines and the 2 conics",
      all((tab[k][0], tab[k][1], tab[k][2], 2**tab[k][3]) == v for k, v in expect.items())
      and set(tab) == set(expect))
# the binary forms on Gamma_+ displayed in the text
m_ = S
disp = {(1, 0): (2 * S - T)**2, (-1, 0): 3 * T**2, (0, 1): 3 * (S - T)**2, (0, -1): (S + T)**2,
        (1, -1): 3 * S**2, (-1, 1): (S - 2 * T)**2, (0, 0): 2 * (S**2 - S * T + T**2),
        (1, 1): 5 * S**2 - 8 * S * T + 2 * T**2, (-1, -1): -S**2 + 4 * S * T + 2 * T**2}
check("(5.7) the nine cell forms on Gamma_+ : six squares and three forms with two simple roots",
      all(zero(ell(cl, conic) - disp[cl]) for cl in CELLS))
three = [disp[(0, 0)].subs(T, 1), disp[(1, 1)].subs(T, 1), disp[(-1, -1)].subs(T, 1)]
check("(5.7) the three non-square forms have non-zero discriminant and pairwise non-zero resultant",
      all(sp.discriminant(f, S) != 0 for f in three) and
      all(sp.resultant(f, g, S) != 0 for f, g in itertools.combinations(three, 2)))
# intersection points of a + b = sqrt3 with the six lines i != j
tv = {(0, 1): 1 + r3, (1, 0): -1, (0, -1): r3 - 1, (-1, 0): 1, (1, -1): (r3 - 1) / 2, (-1, 1): (1 + r3) / 2}
check("(5.4) on a+b=sqrt3 (a=t): the forms with i=j are constants, the six others vanish at six distinct t",
      all(sp.simplify(ell(cl, (1, v, r3 - v))) == 0 for cl, v in tv.items()) and
      len({sp.nsimplify(v) for v in tv.values()}) == 6 and
      all(sp.simplify(sp.diff(ell((i, i), (1, S, r3 - S)), S)) == 0 for i in (-1, 0, 1)))
# Riemann-Hurwitz formula
check("(5.1) 2g-2 = 2^r(-2) + b 2^(r-1)  <=>  g = 1 + 2^(r-2)(b-4), for r = 1..8, b = 0..12",
      all(Fraction(2**r * (-2) + bb * 2**(r - 1) + 2, 2) == 1 + Fraction(2**r, 4) * (bb - 4)
          for r in range(1, 9) for bb in range(0, 13)))

print("# matches" if OK else "# DIFFERS")
sys.exit(0 if OK else 1)
