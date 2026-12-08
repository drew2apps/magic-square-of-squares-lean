# Written with Claude (an AI model). Tier D. Symbolic check of the quartic -> Weierstrass map (Washington Thm 2.17 form).
import sympy as sp
u,v,A,B,C,D,q = sp.symbols('u v A B C D q')
f = A*u**4 + B*u**3 + C*u**2 + D*u + q**2
x = (2*q*(v+q) + D*u)/u**2
y = (4*q**2*(v+q) + 2*q*(D*u + C*u**2) - D**2*u**2/(2*q))/u**3
a1 = D/q; a2 = C - D**2/(4*q**2); a3 = 2*q*B; a4 = -4*q**2*A; a6 = a2*a4
expr = sp.together(y**2 + a1*x*y + a3*y - (x**3 + a2*x**2 + a4*x + a6))
num = sp.numer(expr)
num = sp.expand(num)
# reduce modulo v^2 = f
num_red = sp.rem(sp.Poly(num, v), sp.Poly(v**2 - f, v))
print("forward map residue:", sp.simplify(num_red.as_expr()))
# inverse
X,Y = sp.symbols('X Y')
uu = (2*q*(X + C) - D**2/(2*q))/Y
vv = -q + uu*(uu*X - D)/(2*q)
# check: substitute forward then inverse numerically at random values
import random
for trial in range(3):
    vals = {A: sp.Rational(random.randint(-9,9)), B: sp.Rational(random.randint(-9,9)), C: sp.Rational(random.randint(-9,9)), D: sp.Rational(random.randint(-9,9)), q: sp.Rational(random.randint(1,9))}
    u0 = sp.Rational(random.randint(1,20), random.randint(1,20))
    fv = f.subs(vals).subs(u,u0)
    v0 = sp.sqrt(fv)
    X0 = x.subs(vals).subs({u:u0, v:v0}); Y0 = y.subs(vals).subs({u:u0, v:v0})
    ub = sp.simplify(uu.subs(vals).subs({X:X0, Y:Y0})); vb = sp.simplify(vv.subs(vals).subs({X:X0, Y:Y0}))
    print(trial, sp.simplify(ub-u0), sp.simplify(vb-v0))
