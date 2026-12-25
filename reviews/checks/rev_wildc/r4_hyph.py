# Written with Claude (an AI model). rev_wildC: Hypothesis-H input of C21: the five polynomials in u (t = 2u, r = 2qu, s = 1)
# a, b, N, W+, W- irreducible over Q, positive leading coefficient, and no fixed prime divisor (product = 1 at u = 0).
import sympy as sp
u = sp.symbols('u')
for q in (1889, 130841):
    r = 2*q*u; s1 = r**2 - 1; s2 = 2*r; a = s1 + s2; b = s1 - s2; N = r**2 + 1
    Wp = s1**4 + 2*s1**3*s2 + 2*s1**2*s2**2 - 2*s1*s2**3 + s2**4; Wm = s1**4 - 2*s1**3*s2 + 2*s1**2*s2**2 + 2*s1*s2**3 + s2**4
    polys = [sp.Poly(sp.expand(x), u) for x in (a, b, N, Wp, Wm)]
    irr = [len(sp.factor_list(P.as_expr())[1]) == 1 and sp.factor_list(P.as_expr())[1][0][1] == 1 for P in polys]
    print(q, "irreducible:", irr, " leading coeff > 0:", [P.LC() > 0 for P in polys], " values at u=0:", [P.eval(0) for P in polys],
          " mod q:", [sp.Poly(P.as_expr(), u, modulus=q).as_expr() for P in polys])
