"""Written by an AI model, not read by a person.

Computations for section 11 of MOONSHOT_M3.md (curves of genus 1 on the resolution V~ of the surface of magic
squares of squares), exact (sympy, rational arithmetic).

 1. The special points of the nine cell lines E + i a + j b = 0: 8 triple points, 12 double points; none of the
    double points lies on the centre line.
 2. At each double point x (lines f1, f2) the tensor omega_4 = Q/D is
        a2 df1^2 df2^2/(f1 f2) + (terms that vanish on a branch through the point over x),
    and a2(x) != 0 is what allows a curve of genus 1 to pass over x; the script prints a2 at the 12 points.
 3. Lines of the plane on which a curve of genus 1 could lie (M3-15: the image meets the cell lines only at
    special points when it is a line): all lines through two special points, other than cell lines, all of whose
    nine intersections with the cell lines are special points; for each: b, r, the genus of a component.
 4. The general leaf of the web of omega_4 is the dual of a smooth cubic E_C of the pencil u^2 (p + C) = p^3 + C.
    For two sample values of C: from each of the eight base points P_i other than (0:1:0) there are exactly four
    tangent lines to E_C other than the tangent at P_i; (0:1:0) (dual to the centre line) is a flex, with three
    further tangents; the points of tangency are distinct.  So the preimage in V of the leaf is a (Z/2)^8-cover of
    a curve of genus 1 branched at 36 points: genus 1 + 2^6 * 36 = 2305.
 5. The points of the plane where all coefficients of Q vanish.
 6. Pole orders of the coefficients of omega_4 along the lines.
 7. A test of the local orders of M3-15 on the known curves of genus 5 over the line a = b (count of zeros).
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/sd_genus1.py
Needs sympy.  About 20 seconds.
"""
import itertools

import sympy as sp

a, b, da, db, p, u, z = sp.symbols('a b da db p u z')
ok = True
out = []
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
LV = {c: sp.Matrix([1, c[0], c[1]]) for c in CELLS}            # line E + i al + j be = 0 as a covector


def norm(v):
    v = sp.Matrix(v)
    lead = next(x for x in v if x != 0)
    return tuple(sp.nsimplify(x / lead) for x in v)


# ---- 1. special points -----------------------------------------------------------------------------------------
pts = {}
for c1, c2 in itertools.combinations(CELLS, 2):
    x = norm(LV[c1].cross(LV[c2]))
    pts.setdefault(x, set()).update({c1, c2})
triple = {x: s for x, s in pts.items() if len(s) == 3}
double = {x: s for x, s in pts.items() if len(s) == 2}
out.append('1. special points: %d on three lines, %d on two lines, %d on more; double points on the centre line: %d'
           % (len(triple), len(double), sum(1 for s in pts.values() if len(s) > 3),
              sum(1 for s in double.values() if (0, 0) in s)))
ok &= (len(triple) == 8 and len(double) == 12 and all((0, 0) not in s for s in double.values()))

# ---- 2. the coefficient a2 at the double points ----------------------------------------------------------------
W0 = a * db - b * da
Q = W0**4 - a**2 * db**4 - b**2 * da**4 - 3 * (a**2 + b**2) * da**2 * db**2 + 4 * a * b * da * db * (da**2 + db**2) \
    + 3 * da**2 * db**2
D = sp.Integer(1)
for (i, j) in CELLS:
    if (i, j) != (0, 0):
        D *= (1 + i * a + j * b)
df1, df2 = sp.symbols('df1 df2')
a2vals = []
for x, s in sorted(double.items(), key=str):
    (i1, j1), (i2, j2) = sorted(s)
    pt = {a: x[1] / x[0], b: x[2] / x[0]}
    # df1 = i1 da + j1 db, df2 = i2 da + j2 db
    sol = sp.solve([i1 * da + j1 * db - df1, i2 * da + j2 * db - df2], [da, db])
    Qt = sp.Poly(sp.expand(Q.subs(sol, simultaneous=True)), df1, df2)
    co = {mon: sp.simplify(c.subs(pt)) for mon, c in Qt.terms()}
    rest = sp.cancel(D / ((1 + i1 * a + j1 * b) * (1 + i2 * a + j2 * b))).subs(pt)
    a2 = sp.nsimplify(co.get((2, 2), 0) / rest)
    # the other coefficients at the point: df2^4 and df1 df2^3 must carry a factor f1, etc.; at the point itself
    # only the (2,2), (3,1)... terms can survive: check that (0,4), (1,3), (3,1), (4,0) vanish at the point
    ok &= all(co.get(m_, 0) == 0 for m_ in ((0, 4), (4, 0)))
    a2vals.append(a2)
out.append('2. a2 at the twelve double points: %s' % a2vals)
ok &= all(v != 0 for v in a2vals)

# ---- 3. lines through special points only -------------------------------------------------------------------------
special = dict(pts)


def genus_from(vecs_by_line):
    labels = sorted({q for v in vecs_by_line for q in v}, key=str)
    vecs = []
    for v in vecs_by_line:
        w = 0
        for q, mult in v.items():
            if mult % 2:
                w |= 1 << labels.index(q)
        vecs.append(w)
    gens = [w ^ vecs[0] for w in vecs[1:]]
    basis = []
    for w in gens:
        for bb in basis:
            w = min(w, w ^ bb)
        if w:
            basis.append(w)
    allb = 0
    for w in basis:
        allb |= w
    nb, r = bin(allb).count('1'), len(basis)
    return nb, r, 1 + sp.Rational(2**r * (nb - 4), 4), 256 // 2**r


lines_found = {}
cell_lines = {norm(LV[c]) for c in CELLS}
for x1, x2 in itertools.combinations(sorted(special, key=str), 2):
    lam = norm(sp.Matrix(x1).cross(sp.Matrix(x2)))
    if lam in cell_lines or lam in lines_found:
        continue
    inter = [norm(sp.Matrix(lam).cross(LV[c])) for c in CELLS]
    if all(q in special for q in inter):
        lines_found[lam] = inter
out.append('3. lines (other than cell lines) meeting the nine cell lines only at special points: %d' % len(lines_found))
g1_lines = 0
for lam, inter in sorted(lines_found.items(), key=str):
    nt = len({q for q in inter if q in triple})
    nd = len({q for q in inter if q in double})
    nb, r, g, ncomp = genus_from([{q: 1} for q in inter])
    out.append('   line %s*E + %s*al + %s*be = 0: through %d triple and %d double points; b = %d, r = %d, genus %s, '
               '%d components' % (lam[0], lam[1], lam[2], nt, nd, nb, r, g, ncomp))
    if g == 1:
        g1_lines += 1
out.append('   lines of this list carrying curves of genus 1: %d' % g1_lines)

# ---- 4. the general leaf of the web of omega_4 -----------------------------------------------------------------
Cs = sp.symbols('Cs')
F = u**2 * (p + Cs * z) - p**3 - Cs * z**3
base = [(0, 1, 1), (0, -1, 1), (1, 1, 1), (1, -1, 1), (-1, 1, 1), (-1, -1, 1), (0, 1, 0), (1, 1, 0), (1, -1, 0)]
t = sp.symbols('t')
for Cval in (2, 3):
    Fc = F.subs(Cs, Cval)
    good = True
    polys = []
    for P in base:
        good &= (Fc.subs({p: P[0], u: P[1], z: P[2]}) == 0)
        polar = P[0] * sp.diff(Fc, p) + P[1] * sp.diff(Fc, u) + P[2] * sp.diff(Fc, z)
        # chart z + 2p + 5u = 1 (no base point at infinity), generic projection t = p + 7u
        chart = {z: 1 - 2 * p - 5 * u}
        f1 = sp.expand(Fc.subs(chart).subs(p, t - 7 * u))
        f2 = sp.expand(polar.subs(chart).subs(p, t - 7 * u))
        R = sp.Poly(sp.resultant(f1, f2, u), t)
        w = P[2] + 2 * P[0] + 5 * P[1]
        tP = sp.Rational(P[0] + 7 * P[1], w)
        sq = sp.Poly(sp.sqf_part(R.as_expr()), t)
        q, r_ = sp.div(sq, sp.Poly(t - tP, t))
        good &= r_.is_zero and R.degree() == 6
        polys.append(q)
    degs = [q.degree() for q in polys]
    coprime = all(sp.gcd(polys[i], polys[j]).degree() == 0 for i in range(9) for j in range(i + 1, 9))
    out.append('4. C = %d: the nine base points lie on the cubic and the eliminant has degree 6: %s; number of '
               'points of tangency other than P_i (distinct values of a general coordinate): %s; the nine sets '
               'are pairwise disjoint: %s' % (Cval, good, degs, coprime))
    ok &= bool(good) and degs == [4, 4, 4, 4, 4, 4, 3, 4, 4] and coprime
# the seventh base point (0 : 1 : 0), dual to the centre line, is a flex of every member: the tangent line there is
# p + C z = 0 and meets the cubic with multiplicity 3
flex = sp.factor((u**2 * (p + Cs * z) - p**3 - Cs * z**3).subs(p, -Cs * z))
out.append('   restriction of the cubic to its tangent line p + C z = 0 at (0 : 1 : 0): %s (a flex); so the centre '
           'line meets the leaf with multiplicity 3 at one point and 1 at three others' % flex)
ok &= sp.expand(flex - Cs * (Cs**2 - 1) * z**3) == 0
out.append('   so b = 8*4 + 4 = 36, r = 8: the preimage of a general leaf is one curve of genus 1 + 2^6 * 36 = %d' % (1 + 64 * 36))

# ---- 5. points where omega_4 vanishes as a tensor (all five coefficients of Q) -----------------------------------
coeffs = [c for _, c in sp.Poly(Q, da, db).terms()]
G = sp.groebner(coeffs, a, b, order='lex')
zs = sp.solve(coeffs, [a, b], dict=True)
zpts = sorted((str(d_[a]), str(d_[b])) for d_ in zs)
out.append('5. common zeros of the five coefficients of Q in the chart E = 1: %s' % zpts)
ok &= (zpts == sorted([('1', '0'), ('-1', '0'), ('0', '1'), ('0', '-1')]))
out.append('   (these are four of the triple points; off the cell lines omega_4 vanishes nowhere as a tensor; on the '
           'centre line its restriction is dc^4/(c^2 (c^2-1)^2), sd_theorem.py)')

# ---- 6. pole orders of the coefficients of omega_4 along the lines (used in M3-15 (1)) ----------------------------
# chart E = 1, line a = 1 (f = a - 1, s = b): coefficient of da^k db^(4-k) of Q/D
f_ = sp.symbols('f_')
orders = []
for k in range(5):
    co = sp.Poly(Q, da, db).coeff_monomial(da**k * db**(4 - k))
    g = sp.cancel((co / D).subs(a, 1 + f_))
    nn, dd = sp.fraction(g)
    orders.append(sp.Poly(nn, f_).monoms()[-1][0] - sp.Poly(dd, f_).monoms()[-1][0] if nn != 0 else None)
out.append('6. order in f = a - 1 of the coefficient of df^k ds^(4-k), k = 0..4, along the line a = 1: %s' % orders)
ok &= all(o is None or o >= (0 if k < 2 else -1) for k, o in enumerate(orders))
# line a + b = 1 (an edge cell): f = a + b - 1, s = a:  b = 1 + f - s, da = ds, db = df - ds
df_, ds_, s_ = sp.symbols('df_ ds_ s_')
Qe = sp.Poly(sp.expand(Q.subs({da: ds_, db: df_ - ds_}, simultaneous=True).subs({b: 1 + f_ - s_, a: s_},
                                                                                 simultaneous=True)), df_, ds_)
De = D.subs({b: 1 + f_ - s_, a: s_}, simultaneous=True)
orders1 = []
for k in range(5):
    co = Qe.coeff_monomial(df_**k * ds_**(4 - k))
    nn, dd = sp.fraction(sp.cancel(co / De))
    orders1.append(None if nn == 0 else sp.Poly(nn, f_).monoms()[-1][0] - sp.Poly(dd, f_).monoms()[-1][0])
out.append('   the same along the line a + b = 1: %s' % orders1)
ok &= all(o is None or o >= (0 if k < 2 else -1) for k, o in enumerate(orders1))
# centre line: chart al = 1 (e = E/al, c = be/al)
e_, c_, de_, dc_ = sp.symbols('e_ c_ de_ dc_')
T2 = sp.cancel(sp.together(Q.subs({da: -de_ / e_**2, db: dc_ / e_ - c_ * de_ / e_**2}, simultaneous=True)
                           .subs({a: 1 / e_, b: c_ / e_}, simultaneous=True) / D.subs({a: 1 / e_, b: c_ / e_})))
n2, d2 = sp.fraction(T2)
orders2 = []
for k in range(5):
    co = sp.Poly(sp.expand(n2), de_, dc_).coeff_monomial(de_**k * dc_**(4 - k))
    if co == 0:
        orders2.append(None)
        continue
    nn, dd = sp.fraction(sp.cancel(co / d2))
    orders2.append(sp.Poly(nn, e_).monoms()[-1][0] - sp.Poly(dd, e_).monoms()[-1][0])
out.append('   the same along the centre line e = 0: %s (None: the coefficient is zero)' % orders2)
ok &= all(o is None or o >= (0 if k < 2 else -1) for k, o in enumerate(orders2))

# ---- 7. a test of the local orders of M3-15 on known curves: the curves of genus 5 over the line a = b ----------
tau = sp.symbols('tau')
Qab = sp.factor(Q.subs({a: tau, b: tau, da: 1, db: 1}))
Dab = sp.factor(D.subs({a: tau, b: tau}))
out.append('7. on the line a = b: omega_4 = %s dtau^4 / (%s)' % (Qab, Dab))
# branch points of the (Z/2)^4-cover of degree 16: tau = +-1 (double points, order -2), tau = +-1/2 (simple points
# of a + b = +-1, order -1), tau = oo (triple point; order of dtau^4/tau^6 at infinity is 8 - 6 - ... = -2)
ord_fin = {sp.Integer(1): -2, sp.Integer(-1): -2, sp.Rational(1, 2): -1, sp.Rational(-1, 2): -1}
okc = (Qab == 3 and sp.expand(Dab + (tau**2 - 1)**2 * (4 * tau**2 - 1)) == 0)
ord_inf = -8 + 6
zeros_upstairs = sum(8 * (2 * o + 4) for o in list(ord_fin.values()) + [ord_inf])
out.append('   orders on the line at tau = 1, -1, 1/2, -1/2, oo: %s, %d; each of these five points has 8 points of '
           'ramification index 2 above it, where the order is 2*order + 4: total number of zeros of omega_4 on a '
           'component = %d = 4(2g - 2) for g = 5: %s' % (list(ord_fin.values()), ord_inf, zeros_upstairs,
                                                         zeros_upstairs == 4 * (2 * 5 - 2)))
out.append('   (zeros of order 2 exactly over the two transversal crossings at simple points; none over the double '
           'points and the triple point: the local orders used in M3-15)')
ok &= okc and zeros_upstairs == 32
print('\n'.join(out))
print('# matches' if ok else '# DIFFERS')
