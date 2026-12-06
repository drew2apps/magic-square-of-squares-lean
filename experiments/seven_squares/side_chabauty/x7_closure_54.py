"""Written by an AI model (X7), not read by a person.

The map from a configuration of the side family (K, m) = (5, 4) or (6, 5), e1 = e3 = +1 to the curve
    C+: y^2 = (x + 2) Dt(x),  Dt(x) = V_K(x)^2 + V_K(x) V_m(x) + 1,  V_n(x) = 2 T_n(x/2)
as an exact polynomial identity, and the deduction from C+(Q) = {oo, (-2, 0), (2, +-6)}.
With X = x + i y, p = x^2 + y^2, U = X^4K + Xbar^4K + X^(4K-2) Xbar^2, A = x^2 - y^2, xC = 2 Re(X^4)/p^2:
    (I1)  p^(4K+2) (xC + 2) Dt(xC) = 4 A^2 U Ubar        (polynomial identity in x, y after clearing denominators)
so U = mu Y^{4L} (any mu in Z, any L) gives the rational point (xC, 2 A |mu| q^{2L} / p^(2K+1)) on C+.
    (I2)  xC - 2 = -16 x^2 y^2 / p^2... i.e.  xC = 2  <=>  xy = 0,   xC = -2  <=>  x^2 = y^2.
Usage: python3 -I x7_closure_54.py > x7_closure_54.txt   (both families; the file name is historical)
"""
import sympy as sp
x, y, X = sp.symbols('x y X')
print('# Written by an AI model (X7), not read by a person.')
I = sp.I
Z = x + I * y
Zb = x - I * y
p = x ** 2 + y ** 2
A = x ** 2 - y ** 2
ReX4 = sp.expand((Z ** 4 + Zb ** 4) / 2)
V = lambda n: sp.expand(2 * sp.chebyshevt(n, X / 2))
xC = 2 * ReX4 / p ** 2
for (K, m) in [(5, 4), (6, 5)]:
    U = sp.expand(Z ** (4 * K) + Zb ** (4 * K) + Z ** (2 * (K + m)) * Zb ** (2 * (K - m)))
    Ub = sp.expand(Zb ** (4 * K) + Z ** (4 * K) + Zb ** (2 * (K + m)) * Z ** (2 * (K - m)))
    Dt = sp.expand(V(K) ** 2 + V(K) * V(m) + 1)
    print('K=%d m=%d: Dt =' % (K, m), sp.Poly(Dt, X).as_expr())
    lhs = sp.expand(sp.cancel(p ** (4 * K + 2) * (xC + 2) * Dt.subs(X, xC)))
    rhs = sp.expand(4 * A ** 2 * U * Ub)
    assert sp.expand(lhs - rhs) == 0
    print('(I1) p^%d (xC + 2) Dt(xC) = 4 A^2 U Ubar: verified (sympy, exact)' % (4 * K + 2))
print('     U Ubar real and >= 0; U = mu Y^{4L} gives U Ubar = mu^2 q^{4L}, a rational square, so (xC, 2 A |mu| q^{2L}/p^(2K+1)) is in C+(Q).')
d1 = sp.factor(sp.cancel(xC - 2))
d2 = sp.factor(sp.cancel(xC + 2))
print('(I2) xC - 2 =', d1, ';  xC + 2 =', d2)
assert sp.simplify(d1 + 16 * x ** 2 * y ** 2 / p ** 2) == 0
assert sp.simplify(d2 - 4 * A ** 2 / p ** 2) == 0
print('     so xC = 2 iff xy = 0 and xC = -2 iff x^2 = y^2; in both cases x^2 + y^2 is not an odd prime')
print('     (xy = 0: p = x^2 or y^2; x = +-y: p = 2x^2).  The point at infinity has no xC.')
print('Hence, given C+(Q) = {oo, (-2,0), (2,+-6)} ((5,4): x7_descent_run.txt rank <= 1, x7_torsion.txt rank >= 1,')
print('x7_chabauty.txt; (6,5): x7_descent_run.txt rank <= 2, x7_rank65.txt rank >= 2, x7_chabauty65.txt), the families')
print('(5,4) and (6,5) with e1 = e3 = +1 have no configuration, for all primes, all L, all mu.')
print('# end')
