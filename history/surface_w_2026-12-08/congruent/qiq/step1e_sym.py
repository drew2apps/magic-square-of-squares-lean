# Written with Claude (an AI model). Tier D. Symbolic checks: Z1Z2Z3Z4(iX) = (s1^2 X^2 + s2^2)(bX + a)(aX - b)/2,
# and closed forms of the Jacobians of D and of C_34's rational model.
import sympy as sp
s1, s2, X, c = sp.symbols('s1 s2 X c')
I = sp.I
a = s1 + s2; b = s1 - s2
Z1 = s1*X + s2; Z2 = s1*X - s2; Z3 = (b*X + I*a)/(1 + I); Z4 = (a*X - I*b)/(1 - I)
lhs = sp.expand((Z1*Z2*Z3*Z4).subs(X, I*X))
rhs = sp.expand((s1**2*X**2 + s2**2)*(b*X + a)*(a*X - b)/2)
print('Z1Z2Z3Z4(iX) identity:', sp.simplify(lhs - rhs) == 0)
# Jacobian of y^2 = c*q(X), quartic: Cremona I, J -> y^2 = x^3 - 27 I x - 27 J ; factor the cubic
q = sp.Poly(sp.expand(c*rhs), X)
A4, B3, C2, D1, E0 = [q.coeff_monomial(X**k) for k in (4, 3, 2, 1, 0)]
Iv = sp.expand(12*A4*E0 - 3*B3*D1 + C2**2)
Jv = sp.expand(72*A4*C2*E0 + 9*B3*C2*D1 - 27*A4*D1**2 - 27*E0*B3**2 - 2*C2**3)
x = sp.symbols('x')
cub = sp.factor(x**3 - 27*Iv*x - 27*Jv)
print('Jac D cubic factors:', cub)
Xs = sp.symbols('Xs')
shifted = sp.expand((x**3 - 27*Iv*x - 27*Jv).subs(x, Xs + 3*c*(s1**2 - s2**2)**2))
P = sp.Poly(shifted, Xs)
print('shifted coeffs (Xs^3, Xs^2, Xs, 1):', [sp.factor(P.coeff_monomial(Xs**k)) for k in (3, 2, 1, 0)])
# scale Xs = 36 c * t? try to express Xs^2-coefficient and Xs-coefficient
A2 = sp.factor(P.coeff_monomial(Xs**2)); A1 = sp.factor(P.coeff_monomial(Xs))
print('disc of quadratic factor:', sp.factor(A2**2 - 4*A1))
