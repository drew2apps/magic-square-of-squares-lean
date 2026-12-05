# Written by an AI model (ms), not read by a person.
# Item 2: the 4 directions of the web of omega_4 at a point (a,b) of the plane (chart E=1).
# Q(p) = 2 a p u (p^2-1) + (u^2-1)(u^2-3p^2), u = a p - b  (MOONSHOT_M3.md 10.5), p = db/da.
# Question: does the quartic in p (equivalently the 4 kappa-values) split, or have smaller Galois group,
# over the function field of V = Q(a,b)(sqrt(cell_i/cell_0))?  Compute disc and resolvent cubic and factor.
from sympy import symbols, expand, factor, discriminant, Poly, factor_list, sqrt, simplify
a,b,p,C,z = symbols('a b p C z')
u = a*p - b
Q = expand(2*a*p*u*(p**2-1) + (u**2-1)*(u**2-3*p**2))
P = Poly(Q, p)
print("deg in p:", P.degree(), " leading coeff:", factor(P.LC()))
D = discriminant(Q, p)
print("disc_p factored:", factor(D))
cells = {(i,j): 1 + i*a + j*b for i in (-1,0,1) for j in (-1,0,1)}
# resolvent cubic of monic quartic x^4 + c3 x^3 + c2 x^2 + c1 x + c0
co = [c/P.LC() for c in P.all_coeffs()]
_, c3, c2, c1, c0 = co
R = z**3 - c2*z**2 + (c1*c3 - 4*c0)*z - (c1**2 + c0*c3**2 - 4*c0*c2)
from sympy import together, numer
Rn = numer(together(R))
print("resolvent cubic numerator factor_list over Q(a,b):", [ (f, e) for f,e in factor_list(Rn)[1] ][:5])
print("quartic factor_list over Q(a,b):", factor_list(Q))
# Kappa: first integral C = p(p^2-u^2)/(u^2-1); 4 values at (a,b): eliminate p
K = expand(C*(u**2-1) - p*(p**2-u**2))
from sympy import resultant
RK = resultant(Q, K, p)
print("resultant in C (kappa-quartic) factored:", factor(RK))
