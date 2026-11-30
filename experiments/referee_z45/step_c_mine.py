#!/usr/bin/env python3
"""Written by an AI model (z45), not read by a person.

Own recomputation of X8's R3 (step C), symbolic in (r, s) (here R, S0), without reading X8's step_c.py output.
Quartic Q_b(s) = (m - n s)(n + m s)(1 - s^2) (Lean `quartic_b`), Frey map of Lean `quartic_b_frey`:
x = (n^2 - m^2)(s + 1)/(s - 1).  Curve E: y^2 = x (x + (m+n)^2)(x - (m-n)^2).
 (1) identity of the Frey map;  (2) x(-s) as a function of x(s);  (3) for T in E[2] the equation x(sigma P) = x(P + T)
 with x(sigma P) = x(-s0) (t0 rational, s0 = -i t0); its roots and the resulting t0 = i s0;
 (4) the special points (P in E[2]);  (5) halving criterion over Q and over Q(i) for the 2-torsion points;
 (6) numerical: PARI elltors on 300 curves E(a, b) and E(b, a) of the family (torsion order 4 expected).
"""
import sympy as sp, random
from math import gcd

R, S0, s, x = sp.symbols("R S0 s x")
I = sp.I
m, n = R**2 - S0**2, 2*R*S0
a, b = m + n, m - n
c = n**2 - m**2
Q = (m - n*s)*(n + m*s)*(1 - s**2)
X = c*(s + 1)/(s - 1)
# (1): y = 2 c Y/(s-1)^2, Y^2 = Q  ->  y^2 = 4 c^2 Q/(s-1)^4
lhs = 4*c**2*Q/(s - 1)**4
rhs = X*(X + a**2)*(X - b**2)
print("(1) Frey identity holds:", sp.simplify(lhs - rhs) == 0)
# (2)
Xneg = X.subs(s, -s)
print("(2) x(-s) == (a b)^2 / x(s):", sp.simplify(Xneg - (a*b)**2/X) == 0, "; c == -a b:", sp.expand(c + a*b) == 0)
g = (a*b)**2/x
e = [sp.Integer(0), -a**2, b**2]
def xplusT(ei):
    o = [f for f in e if f is not ei]
    return ei + (ei - o[0])*(ei - o[1])/(x - ei)
cases = {"O": x, "(0,0)": xplusT(e[0]), "(-a^2,0)": xplusT(e[1]), "(b^2,0)": xplusT(e[2])}
for name, xt in cases.items():
    num = sp.factor(sp.numer(sp.together(g - xt)))
    roots = sp.solve(num, x)
    ts = []
    for xr in roots:
        # invert x = c (s+1)/(s-1):  s = (x + c)/(x - c)
        sv = sp.simplify((xr + c)/(xr - c)) if sp.simplify(xr - c) != 0 else sp.oo
        ts.append(sp.oo if sv == sp.oo else sp.simplify(I*sv))
    print("(3) T =", name, ": numerator", num, "| x-roots", roots, "| t0 = i s0:", ts)
for ei in e + [sp.oo]:
    if ei == sp.oo:
        print("(4) special x = oo: s = 1, t0 = i"); continue
    sv = sp.simplify((ei + c)/(ei - c))
    print("(4) special x =", ei, ": s0 =", sv, ", t0 =", sp.simplify(I*sv))
# (5) halving: (e_i, 0) in 2E(F) iff e_i - e_j, e_i - e_l squares in F
for i in range(3):
    o = [e[j] for j in range(3) if j != i]
    print("(5) T_%d: differences" % (i + 1), [sp.factor(e[i] - o[0]), sp.factor(e[i] - o[1])])
print("    sum check a^2 + b^2 - 2 k^2 =", sp.expand(a**2 + b**2 - 2*(R**2 + S0**2)**2))
# (6) numerical torsion
import cypari2
pari = cypari2.Pari()
rng = random.Random(5); bad = 0; cnt = 0
while cnt < 300:
    r_ = rng.randint(2, 3000); s_ = rng.randint(1, r_ - 1)
    if gcd(r_, s_) != 1 or (r_ - s_) % 2 == 0: continue
    A = r_*r_ + 2*r_*s_ - s_*s_; B = abs(r_*r_ - 2*r_*s_ - s_*s_)
    if B == 1: continue
    for (u, w) in ((A, B), (B, A)):
        E = pari.ellinit([0, u*u - w*w, 0, -u*u*w*w, 0])
        if int(pari.elltors(E)[0]) != 4: bad += 1
    cnt += 1
print("(6) PARI elltors on 300 random (r,s), both curves: orders != 4:", bad)
