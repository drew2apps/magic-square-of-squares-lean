"""Written by an AI model, not read by a person.

CK3-4: the web of omega_4, re-derived (exact, sympy).
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m3_check/ck4_web.py
 1. Q(a, b; 1, p) with b = a p - u equals 2 a p u (p^2-1) + (u^2-1)(u^2-3p^2)   (identity of the report).
 2. For C = p(p^2-u^2)/(u^2-1):  C_p + a*C_u = -Q/(u^2-1)^2.  Hence along ANY arc b = b(a) with Q(a,b,b') = 0
    (p = b', u = a p - b, so du/da = a p'):  dC/da = p' (C_p + a C_u) = 0 wherever u^2 != 1.  No uniqueness of
    solutions, no genericity of the arc and no Legendre transform is used in this step.
 3. Lines: which lines b = p0 a - u0 and a = a0 are leaves; the line at infinity.
 4. The pencil  lam*p(p^2-u^2) + mu*w(w^2-u^2) = 0: base points; ALL singular members over Q-bar, by elimination
    in the three affine charts of the (p:u:w)-plane, lam = 1 and mu = 1 separately; Euler-number count 12.
 5. The duals of the two conic components; the symmetry of omega_4 under the eight symmetries of the arrangement.
 6. The discriminant of Q in p (where two of the four directions coincide).
"""
import sys

sys.dont_write_bytecode = True
import sympy as sp

a, b, p, u, w, C, lam, mu, s = sp.symbols('a b p u w C lam mu s')
da, db = sp.symbols('da db')
ok = True

u0 = a * db - b * da
Q = (u0**4 - a**2 * db**4 - b**2 * da**4 - 3 * (a**2 + b**2) * da**2 * db**2
     + 4 * a * b * da * db * (da**2 + db**2) + 3 * da**2 * db**2)
D = (1 - a**2) * (1 - b**2) * (1 - (a - b)**2) * (1 - (a + b)**2)

# 1
Qp = Q.subs({da: 1, db: p})
lhs = sp.expand(Qp.subs(b, a * p - u))
rhs = sp.expand(2 * a * p * u * (p**2 - 1) + (u**2 - 1) * (u**2 - 3 * p**2))
t1 = sp.expand(lhs - rhs) == 0
print("1. Q(a, ap-u; 1, p) = 2apu(p^2-1) + (u^2-1)(u^2-3p^2):", t1)
ok &= t1

# 2
Cf = p * (p**2 - u**2) / (u**2 - 1)
expr = sp.simplify((sp.diff(Cf, p) + a * sp.diff(Cf, u)) * (u**2 - 1)**2 + rhs)
t2 = expr == 0
print("2. C_p + a*C_u = -Q/(u^2-1)^2 identically in (a, p, u):", t2)
ok &= t2
print("   Q is linear in a for fixed (p, u): coefficient of a:", sp.factor(sp.diff(rhs, a)),
      "; constant term:", sp.factor(rhs.subs(a, 0)))

# 3 lines
p0, u0s, a0 = sp.symbols('p0 u0 a0')
onl = sp.Poly(sp.expand(rhs.subs({p: p0, u: u0s})), a)
c1, c0 = sp.factor(onl.coeff_monomial(a)), sp.factor(onl.coeff_monomial(1))
print("3. on the line b = p0*a - u0:  Q = (%s)*a + (%s)" % (c1, c0))
sols = sp.solve([c1, c0], [p0, u0s], dict=True)
leaves = sorted({(sp.nsimplify(sol[p0]), sp.nsimplify(sol[u0s])) for sol in sols}, key=str)
print("   non-vertical lines that are leaves, (p0, u0):", leaves, " number:", len(leaves))
cells = {(-sp.Rational(i, j), sp.Rational(1, j)) for i in (-1, 0, 1) for j in (-1, 1)}
other = [l for l in leaves if l not in cells]
print("   of these, cell lines (1 + i a + j b = 0, j != 0):", len([l for l in leaves if l in cells]),
      "; others:", other)
ok &= (len(leaves) == 11 and len(other) == 5)
vert = sp.factor(sp.Poly(Q.subs({da: 0, db: 1}), a, b).as_expr())
print("   on a vertical line a = a0 (da = 0):  Q =", vert, "-> leaves a = 0, a = 1, a = -1")
ok &= (sp.expand(vert - a**2 * (a**2 - 1)) == 0)
print("   the line at infinity of the chart is the centre cell line E = 0 (a ramification curve, treated separately)")
print("   so the lines that are leaves and not cell lines: a = 0, b = 0, and the four lines b = +-a -+ sqrt(3), "
      "+-a +- sqrt(3) (a +- b = +- sqrt 3): 6 lines")

# 4 pencil
F = lam * p * (p**2 - u**2) + mu * w * (w**2 - u**2)
print("4. pencil  lam*p(p^2-u^2) + mu*w(w^2-u^2);  with w = 1, lam = 1, mu = C it is  p^3 + C - u^2 (p + C) "
      "= 0, the level curve of C:", sp.expand(F.subs({w: 1, lam: 1, mu: C}) - (p**3 + C - u**2 * (p + C))) == 0)
base = sp.solve([p * (p**2 - u**2), (1 - u**2)], [p, u], dict=True)
base_aff = sorted({(sol[p], sol[u]) for sol in base}, key=str)
base_inf = sp.solve(p * (p**2 - u**2), p)     # w = 0: p(p^2-u^2) = 0 -> (0:1:0), (1:1:0), (-1:1:0)
print("   base points: affine", base_aff, "and at infinity (p:u:0) with p/u in",
      sorted([sp.nsimplify(r / u) for r in base_inf], key=str),
      "-> %d distinct base points" % (len(base_aff) + 3))
duals = sorted({(-sp.Rational(i, j), sp.Rational(1, j)) for i in (-1, 0, 1) for j in (-1, 1)}, key=str)
print("   the six affine base points are the duals (p, u) = (-i/j, 1/j) of the cell lines with j != 0:",
      sorted(base_aff, key=str) == duals,
      "; the three at infinity are the duals of a = 1, a = -1 (vertical) and of the line at infinity E = 0")
ok &= (len(base_aff) == 6 and sorted(base_aff, key=str) == duals)
sing_params = set()
for (norm_name, norm) in (("lam=1", {lam: 1}), ("mu=1", {mu: 1})):
    par = mu if lam in norm else lam
    for chart in ({w: 1}, {p: 1}, {u: 1}):
        Fc = F.subs(norm).subs(chart)
        vs = [v for v in (p, u, w) if v not in chart]
        eqs = [Fc, sp.diff(Fc, vs[0]), sp.diff(Fc, vs[1])]
        G = sp.groebner(eqs, vs[0], vs[1], par, order='lex')
        elim = [g for g in G.exprs if g.free_symbols <= {par}]
        if elim:
            gg = sp.factor(sp.gcd_list(elim))
            for r in sp.roots(sp.Poly(gg, par)):
                sing_params.add((sp.Integer(1), r) if lam in norm else (r, sp.Integer(1)))
            print("   chart %s, %s: singular members where %s = 0" % (chart, norm_name, gg))
        else:
            print("   chart %s, %s: no condition (should not happen)" % (chart, norm_name))
            ok = False
members = sorted({(sp.nsimplify(x / (x if x != 0 else y)) if False else (x, y)) for (x, y) in sing_params}, key=str)
proj = set()
for (x, y) in sing_params:
    proj.add('oo' if x == 0 else str(sp.nsimplify(y / x)))
print("   singular members, C = mu/lam in:", sorted(proj))
ok &= (proj == {'0', '1', '-1', 'oo'})
print("   C = 0:", sp.factor(F.subs({lam: 1, mu: 0})), ";  C = oo:", sp.factor(F.subs({lam: 0, mu: 1})),
      ";  C = 1:", sp.factor(F.subs({lam: 1, mu: 1})), ";  C = -1:", sp.factor(F.subs({lam: 1, mu: -1})))
# conic and line for C = +-1 meet transversally?
for sgn in (1, -1):
    con = p**2 - sgn * p * w + w**2 - u**2
    lin = p + sgn * w
    pts = sp.solve([con.subs(w, 1), lin.subs(w, 1)], [p, u], dict=True)
    print("   C = %d: conic %s (discriminant of the form: %s, smooth) and line %s meet in %d distinct points"
          % (sgn, con, sp.Matrix([[sp.diff(con, x, y) for x in (p, u, w)] for y in (p, u, w)]).det(), lin, len(pts)))
    ok &= (len(pts) == 2)
print("   Euler numbers: three concurrent lines 4, conic + transversal line 2: 4 + 4 + 2 + 2 = 12 = the Euler "
      "number of the blow-up of the plane in 9 distinct points; so there is no further singular member "
      "(independent of the elimination)")

# 5 duals of the conics
for sgn in (1, -1):
    # conic u^2 = p^2 - sgn*p + 1; tangent line at (p, u):  a = du/dp, b = a p - u
    uu = sp.symbols('uu')
    aa = (2 * p - sgn) / (2 * uu)
    bb = aa * p - uu
    val = sp.simplify((4 * (aa**2 - sgn * aa * bb + bb**2) - 3).subs(uu, sp.sqrt(p**2 - sgn * p + 1)))
    q_on = sp.simplify(rhs.subs({a: aa, u: uu}).subs(uu, sp.sqrt(p**2 - sgn * p + 1)))
    print("   dual of u^2 = p^2 - (%d)p + 1 is the conic 4(a^2 - (%d)ab + b^2) = 3: %s; Q vanishes on it: %s"
          % (sgn, sgn, val == 0, q_on == 0))
    ok &= (val == 0 and q_on == 0)
syms = [({a: b, b: a, da: db, db: da}, "a <-> b"), ({a: -a, da: -da}, "a -> -a"), ({b: -b, db: -db}, "b -> -b")]
inv = []
for sub, nm in syms:
    inv.append(sp.simplify((Q / D).subs(sub, simultaneous=True) - Q / D) == 0)
print("   omega_4 = Q/D is invariant under a <-> b, a -> -a, b -> -b (generators of the group of order 8):", inv)
ok &= all(inv)

# 6 discriminant
disc = sp.factor(sp.discriminant(sp.Poly(Qp, p), p))
print("6. leading coefficient of Q in p:", sp.factor(sp.Poly(Qp, p).LC()))
print("   discriminant of Q in p:", disc)
quart = a**4 - 2 * a**2 * b**2 + 2 * a**2 + b**4 + 2 * b**2 - 3
t6 = sp.expand(disc + 432 * a**2 * b**2 * D * quart) == 0
print("   = -432 a^2 b^2 * D * T,  T = (a^2-b^2)^2 + 2(a^2+b^2) - 3:", t6)
QT = sp.Poly(sp.expand(Q.subs({da: sp.diff(quart, b), db: -sp.diff(quart, a)})), a, b)
remT = sp.rem(QT, sp.Poly(quart, a, b), a)
print("   the quartic T (two directions of the web coincide along it) is itself an integral curve: %s"
      "   (remainder of Q(T_b, -T_a) modulo T is zero: %s)" % (remT.is_zero, remT.is_zero))
ok &= t6 and (not remT.is_zero)
print("# matches" if ok else "# DIFFERS")
