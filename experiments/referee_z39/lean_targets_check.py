"""Written by an AI model (z39), not read by a person.  Checks (sympy, exact) the pair-coordinate definitions and the
four identities proposed as Lean targets in reports/z39.md, item (a):
  Q m n u v f = gm (0, +-2) (V or cj V), with V the coordinates of v^4 Q(-iu/v) as in coords_quartic_p14/p23:
  V = (q0 v^4 - q2 u^2 v^2 + q4 u^4, -q1 u v^3 + q3 u^3 v) for Q(s) = sum q_k s^k."""
import sympy as sp
m, n, u, v, s = sp.symbols('m n u v s')
S, D = m**2 + n**2, m**2 - n**2
qp = S*s**2 - 2*D*s + S
L1, L2, L3, L4 = m - n*s, m + n*s, n + m*s, n - m*s
def coords(Qs):
    c = sp.Poly(sp.expand(Qs), s).all_coeffs()[::-1]
    c += [0]*(5 - len(c))
    return (sp.expand(c[0]*v**4 - c[2]*u**2*v**2 + c[4]*u**4), sp.expand(-c[1]*u*v**3 + c[3]*u**3*v)), c
gm = lambda p, q: (sp.expand(p[0]*q[0] - p[1]*q[1]), sp.expand(p[0]*q[1] + p[1]*q[0]))
cj = lambda p: (p[0], sp.expand(-p[1]))
P0, P8 = (m*v, n*u), (n*v, m*u)
PL, PU = ((m+n)*(u-v), (m-n)*(u+v)), ((m-n)*(u-v), (m+n)*(u+v))
def Q(f):
    a = gm(P0, cj(P8) if f[0] else P8); a = gm(a, cj(PL) if f[1] else PL); return gm(a, cj(PU) if f[2] else PU)
print("Written by an AI model (z39), not read by a person.  Output of lean_targets_check.py.")
V = {}
for name, Qs in (("V14", qp*L1*L4), ("V23", qp*L2*L3), ("V13", qp*L1*L3), ("V24", qp*L2*L4)):
    V[name], c = coords(Qs)
    print(f"{name}: q0..q4 = {[sp.factor(x) for x in c]}")
# the coefficients in SecondDescentIdentities.coords_quartic_p14 / p23
K14 = m**4 + 2*m**3*n + 2*m**2*n**2 - 2*m*n**3 + n**4
K23 = m**4 - 2*m**3*n + 2*m**2*n**2 + 2*m*n**3 + n**4
lean14 = (sp.expand(m*n*S*v**4 - 2*(m**4 + m**3*n + m*n**3 - n**4)*u**2*v**2 + m*n*S*u**4), sp.expand(K14*(u*v**3 - u**3*v)))
lean23 = (sp.expand(m*n*S*v**4 - 2*(-m**4 + m**3*n + m*n**3 + n**4)*u**2*v**2 + m*n*S*u**4), sp.expand(K23*(u**3*v - u*v**3)))
print("V14 = coords_quartic_p14 right side:", V["V14"] == lean14, "; V23 = coords_quartic_p23 right side:", V["V23"] == lean23)
two, mtwo = (0, 2), (0, -2)
tests = [((False, False, False), gm(mtwo, cj(V["V23"]))), ((False, True, True), gm(two, V["V14"])),
         ((True, True, True), gm(two, V["V13"])), ((True, False, False), gm(mtwo, cj(V["V24"])))]
for f, rhs in tests:
    print(f"Q f = {f}: identity holds: {Q(f) == rhs}")
# division lemmas: GSq d (gm (0,2) p) -> GSq d p via c = (a+b)/2, e = (b-a)/2 ; GSq d (gm (0,-2) p) via c = (a-b)/2, e = (a+b)/2
a, b, d, x, y = sp.symbols('a b d x y')
g2 = gm(two, (x, y)); gm2 = gm(mtwo, (x, y))
# from d*g2 = (a^2-b^2, 2ab) solve for x, y and test
sol = sp.solve([d*g2[0] - (a**2 - b**2), d*g2[1] - 2*a*b], [x, y], dict=True)[0]
c_, e_ = (a + b)/2, (b - a)/2
print("of_gm_two:", sp.simplify(d*sol[x] - (c_**2 - e_**2)) == 0 and sp.simplify(d*sol[y] - 2*c_*e_) == 0)
sol = sp.solve([d*gm2[0] - (a**2 - b**2), d*gm2[1] - 2*a*b], [x, y], dict=True)[0]
c_, e_ = (a - b)/2, (a + b)/2
print("of_gm_neg_two:", sp.simplify(d*sol[x] - (c_**2 - e_**2)) == 0 and sp.simplify(d*sol[y] - 2*c_*e_) == 0)
