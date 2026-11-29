# Written by an AI model (z38), not read by a person.  Theorem P4 residual case p = 5 done directly:
# U = X^16 + Xbar^16 + e3 X^14 Xbar^2 for X | 5; a solution needs U = mu * Y^4 with |mu| = |N_c| = 11, N(Y) = q.
from math import isqrt
import sympy
def gm(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def gp(x, n):
    r = (1, 0)
    for _ in range(n): r = gm(r, x)
    return r
for X in [(2, 1), (2, -1), (1, 2), (1, -2)]:
    Xb = (X[0], -X[1])
    for e3 in (1, -1):
        A = gp(X, 16); B = gp(Xb, 16); C = gm(gp(X, 14), gp(Xb, 2))
        U = (A[0]+B[0]+e3*C[0], A[1]+B[1]+e3*C[1])
        Nc = gp(X, 4); Nc2 = gm(gp(X, 2), gp(Xb, 2)); Nc3 = gp(Xb, 4)
        N = (Nc[0]+e3*Nc2[0]+Nc3[0], Nc[1]+e3*Nc2[1]+Nc3[1])
        cont = sympy.gcd(U[0], U[1])
        n2 = U[0]**2 + U[1]**2
        # q^2 = |U|/|mu|  with |mu| = |N_c|  ->  q^4 = n2 / N_c^2
        r = sympy.Rational(n2, N[0]**2)
        q4 = r if r.q == 1 else None
        q = sympy.integer_nthroot(int(q4), 4) if q4 else None
        print("X=%s e3=%+d N_c=%s content(U)=%s |U|^2/N_c^2 integer: %s fourth power: %s" % (X, e3, N, cont, q4 is not None, q))
