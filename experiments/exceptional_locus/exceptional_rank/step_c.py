#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.

Step C for the square type, uniformly in (r, s) (here (p, q) to avoid a clash with the variable s):
m = p^2 - q^2, n = 2pq, a = m + n, b = m - n (signed), c = n^2 - m^2 = -a b.
 1. Q_b(s) = (m - n s)(n + m s)(1 - s^2); x = c (s + 1)/(s - 1), y = 2 c Y/(s - 1)^2 maps Y^2 = Q_b(s)
    to E: y^2 = x (x + a^2)(x - b^2)   (sympy identity in p, q, s).
 2. s -> -s acts as x -> g(x) = c^2/x = a^2 b^2/x.
 3. For T in E[2] = {O, (0,0), (-a^2,0), (b^2,0)}: the equation g(x) = x(P + T) (which is what
    sigma P = -P + T and sigma P = P + T both give, as T = -T), cleared of denominators, is solved
    over Q(p, q, i); each root gives s = (x + c)/(x - c) and t = i s.  Expected: t in {0, inf, 1, -1},
    plus the special points x in {inf, 0, -a^2, b^2} (P in E[2]).
"""
import sympy as sp

p, q, s, Y, x = sp.symbols("p q s Y x")
I = sp.I
m, n = p**2 - q**2, 2*p*q
a, b = m + n, m - n
c = n**2 - m**2
assert sp.expand(c + a*b) == 0

Qb = (m - n*s)*(n + m*s)*(1 - s**2)
X = c*(s + 1)/(s - 1)
Yv = 2*c*Y/(s - 1)**2
lhs = (Yv**2).subs(Y**2, Qb)
lhs = sp.together(lhs.subs(Y, sp.sqrt(Qb)))
rhs = X*(X + a**2)*(X - b**2)
print("1. Frey map identity:", sp.simplify(lhs - rhs) == 0)

Xm = X.subs(s, -s)
print("2. g(x) = c^2/x:", sp.simplify(Xm - c**2/X) == 0)

g = c**2/x
roots = {"O": None, "T1": 0, "T2": -a**2, "T3": b**2}
E3 = [0, -a**2, b**2]
def add_T(e):
    others = [f for f in E3 if sp.simplify(f - e) != 0]
    return e + (e - others[0])*(e - others[1])/(x - e)
out = {}
for name, e in roots.items():
    rhsT = x if e is None else add_T(e)
    eq = sp.factor(sp.numer(sp.together(g - rhsT)))
    sols = sp.solve(eq, x)
    ts = []
    for xr in sols:
        sv = sp.simplify((xr + c)/(xr - c)) if sp.simplify(xr - c) != 0 else sp.oo
        ts.append(sp.simplify(I*sv) if sv != sp.oo else sp.oo)
    out[name] = (eq, sols, ts)
    print("3.", name, "equation:", eq, "| roots x:", sols, "| t = i s:", ts)
# the special points P in E[2] (where the addition formula is not used)
for e in [0, -a**2, b**2]:
    sv = sp.simplify((e + c)/(e - c))
    print("   special point x =", e, ": t =", sp.simplify(I*sv))
print("   special point x = oo : s = 1, t = i")
