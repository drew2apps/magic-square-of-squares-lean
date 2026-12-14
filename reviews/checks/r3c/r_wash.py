# Written with Claude (an AI model). Reviewer's own derivation/check of the quartic -> Weierstrass map (Washington
# Thm 2.17 as recalled, re-verified symbolically here) and of the completion to S: y^2 = x^3 + 4 n^2 x.
import sympy as sp
s1, s2, t, Y1 = sp.symbols('s1 s2 t Y1')
ab = s1**2 - s2**2; M = s1*s2; n = ab*M
A = -ab*s2**2; q = ab
a, b, c, d = A, 4*A, 6*A, 4*A
u = t - 1
v = sp.symbols('v')
X = (2*q*(v+q) + d*u)/u**2
Yw = (4*q**2*(v+q) + 2*q*(d*u + c*u**2) - d**2*u**2/(2*q))/u**3
a1 = d/q; a2 = c - d**2/(4*q**2); a3 = 2*q*b; a4 = -4*q**2*a; a6 = a2*a4
quart = a*u**4 + b*u**3 + c*u**2 + d*u + q**2
expr = Yw**2 + a1*X*Yw + a3*Yw - (X**3 + a2*X**2 + a4*X + a6)
num = sp.numer(sp.together(expr))
# reduce modulo v^2 = quart
num = sp.expand(num)
red = sp.rem(sp.Poly(num, v), sp.Poly(v**2 - quart, v)).as_expr()
print('E_W equation holds on the quartic:', sp.simplify(red) == 0)
# quartic equals ab*(s1^2 - s2^2 t^4)?
print('quartic = ab(s1^2 - s2^2 t^4):', sp.expand(quart - ab*(s1**2 - s2**2*t**4)) == 0)
xs = X - 2*ab*s2**2; ys = Yw + (a1*X + a3)/2
expr2 = ys**2 - (xs**3 + 4*n**2*xs)
num2 = sp.expand(sp.numer(sp.together(expr2)))
red2 = sp.rem(sp.Poly(num2, v), sp.Poly(v**2 - quart, v)).as_expr()
print('S equation y^2 = x^3 + 4n^2 x holds:', sp.simplify(red2) == 0)
# kappa = image of (u,v) = (0,-q): (X,Yw) = (-a2, a1 a2 - a3)
Xk = -a2; Yk = a1*a2 - a3
xk = sp.simplify(Xk - 2*ab*s2**2); yk = sp.simplify(Yk + (a1*Xk + a3)/2)
print('kappa on S: x =', sp.factor(xk), ' y =', sp.factor(yk))
print('kappa on S check:', sp.simplify(yk**2 - xk**3 - 4*n**2*xk) == 0)
