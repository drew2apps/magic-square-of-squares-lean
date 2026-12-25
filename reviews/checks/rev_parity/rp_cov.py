# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D (sympy exact).
# Normalise the sextic covariant of a binary quartic so that 27 g6^2 = H^3 - 48 I g^2 H - 64 J g^3 (Cremona's syzygy).
import sympy as sp
A_, B_, C_, D_, E_, X, Z, k = sp.symbols('a b c d e X Z k')
g = A_*X**4 + B_*X**3*Z + C_*X**2*Z**2 + D_*X*Z**3 + E_*Z**4
I = 12*A_*E_ - 3*B_*D_ + C_**2
J = 72*A_*C_*E_ + 9*B_*C_*D_ - 27*A_*D_**2 - 27*E_*B_**2 - 2*C_**3
H = (3*B_**2 - 8*A_*C_)*X**4 + 4*(B_*C_ - 6*A_*D_)*X**3*Z + 2*(2*C_**2 - 24*A_*E_ - 3*B_*D_)*X**2*Z**2 + 4*(C_*D_ - 6*B_*E_)*X*Z**3 + (3*D_**2 - 8*C_*E_)*Z**4
jac = sp.expand(sp.diff(g, X)*sp.diff(H, Z) - sp.diff(g, Z)*sp.diff(H, X))
lhs = sp.expand(27*k**2*jac**2); rhs = sp.expand(H**3 - 48*I*g**2*H - 64*J*g**3)
sol = sp.solve(sp.Poly(lhs - rhs, X, Z, A_, B_, C_, D_, E_).coeffs()[0], k)
for kk in sol:
    print('k =', kk, 'syzygy holds:', sp.expand(lhs.subs(k, kk) - rhs) == 0)
