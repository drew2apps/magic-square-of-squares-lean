# Written with Claude (an AI model). Reviewer's own check of the F_c identities and of the chi-sum algebra.
import sympy as sp
s1, s2, t, w = sp.symbols('s1 s2 t w')
M = s1*s2; ab = s1**2 - s2**2; ch = s1**2 + s2**2
F8 = -M**2*t**8 + (s1**4 + s2**4)*t**4 - M**2
# w = e0 y1 y2 t^2 with e0 y1^2 = s1^2 - s2^2 t^4 and e0 y2^2 = s1^2 - s2^2 t^-4:
y1sq_e0 = s1**2 - s2**2*t**4; y2sq_e0 = s1**2 - s2**2/t**4
print('w^2 = F8 :', sp.simplify(y1sq_e0*y2sq_e0*t**4 - F8) == 0)
print('c=i identity w^2 - ab^2 t^4 = -M^2 (t^4-1)^2 :', sp.expand(F8 - ab**2*t**4 + M**2*(t**4-1)**2) == 0)
P = (ch**2*t**2 - 2*M**2*(1 + t**4))/ab
print('c=1 identity P^2 - F8 = (M ch/ab)^2 (t^2-1)^4 :', sp.simplify(P**2 - F8 - (M*ch/ab)**2*(t**2-1)**4) == 0)
print('P(+-1) = ab :', sp.simplify(P.subs(t,1) - ab) == 0, sp.simplify(P.subs(t,-1) - ab) == 0)
print('P(+-i) :', sp.simplify(P.subs(t, sp.I)), )
