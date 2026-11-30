# Written by an AI model (z49), not read by a person.
# (1) Lemma X7-M8 / 7G-M-1 re-derived: exhaustive check of the mod-8 statement over residues; (2) the map to C+:
# identities (I1), (I2) re-derived from |P(u)|^2 = 3 + V_1 + V_{K+m} + V_{2K}... for (K,m) = (5,4), (6,5), e1 = e3 = +1.
import itertools, sympy as sp
print("# Written by an AI model (z49), not read by a person.")
# ---- (1) mod 8 over Z[i]/(8): odd-norm X, Y; U = e1 X^{4K} + Xb^{4K} + e3 X^{2(K+m)} Xb^{2(K-m)}
def mul(a, b, M=8):
    return ((a[0]*b[0] - a[1]*b[1]) % M, (a[0]*b[1] + a[1]*b[0]) % M)
def pw(a, n, M=8):
    r = (1, 0)
    for _ in range(n): r = mul(r, a, M)
    return r
odd = [(a, b) for a in range(8) for b in range(8) if (a*a + b*b) % 2 == 1]
fails = 0; cases = 0
for K in range(1, 13):
    for m in range(1, K):
        for e1, e3 in itertools.product((1, -1), repeat=2):
            for X in odd:
                Xb = (X[0], (-X[1]) % 8)
                t1 = pw(X, 4*K); t2 = pw(Xb, 4*K); t3 = mul(pw(X, 2*(K+m)), pw(Xb, 2*(K-m)))
                U = ((e1*t1[0] + t2[0] + e3*t3[0]) % 8, (e1*t1[1] + t2[1] + e3*t3[1]) % 8)
                cases += 1
                if U != ((1 + e1 + e3) % 8, 0): fails += 1
print("(1) U = 1 + e1 + e3 (mod 8) for all odd-norm X mod 8, K <= 12, 0 < m < K, all signs:", cases, "cases,", fails, "failures")
print("    Y^{4L} = 1 (mod 8) for odd-norm Y:", all(pw(Y, 4) == (1, 0) for Y in odd))
print("    so mu = U/Y^{4L} = 1 + e1 + e3 (mod 8) when mu in Z;  +-3^j (j odd) mod 8:", sorted(set([pow(3, j, 8) for j in range(1, 20, 2)] + [(-pow(3, j, 8)) % 8 for j in range(1, 20, 2)])),
      "; 1 + e1 + e3 for e1 = 1: e3 = -1 -> 1, e3 = +1 -> 3")
# ---- (2) identities
x, y = sp.symbols('x y', real=True); X = sp.symbols('X')
def V(n, t):  # V_n(u + 1/u) = u^n + u^-n, V_0 = 2
    a, b = sp.Integer(2), t
    if n == 0: return a
    for _ in range(n - 1): a, b = b, sp.expand(t*b - a)
    return b
Dt_given = {
 (5, 4): X**10 + X**9 - 10*X**8 - 9*X**7 + 35*X**6 + 27*X**5 - 50*X**4 - 30*X**3 + 25*X**2 + 10*X + 1,
 (6, 5): X**12 + X**11 - 12*X**10 - 11*X**9 + 54*X**8 + 44*X**7 - 112*X**6 - 77*X**5 + 105*X**4 + 55*X**3 - 36*X**2 - 10*X + 5}
for (K, m), Dt in Dt_given.items():
    # U = X^{4K} + Xb^{4K} + X^{2(K+m)} Xb^{2(K-m)} = Xb^{4K} P(w), w = (X/Xb)^2, P(w) = w^{2K} + w^{K+m} + 1
    # |P(w)|^2 = P(w) P(1/w) = 3 + V_{2K} + V_{K+m} + V_{K-m}  (w on the unit circle), in terms of xC = w + 1/w
    D = sp.expand(3 + V(2*K, X) + V(K + m, X) + V(K - m, X))
    print("(2) K,m = %d,%d: 3 + V_%d + V_%d + V_%d == X7's Dt:" % (K, m, 2*K, K+m, K-m), sp.expand(D - Dt) == 0,
          "; = V_K^2 + V_K V_m + 1:", sp.expand(V(K, X)**2 + V(K, X)*V(m, X) + 1 - Dt) == 0)
    Z = x + sp.I*y; Zb = x - sp.I*y
    p_ = x**2 + y**2; A = x**2 - y**2
    U = sp.expand(Z**(4*K) + Zb**(4*K) + Z**(2*(K+m))*Zb**(2*(K-m)))
    Ub = sp.expand(Zb**(4*K) + Z**(4*K) + Zb**(2*(K+m))*Z**(2*(K-m)))
    xC = 2*sp.re(sp.expand(Z**4)) / p_**2
    xC = sp.simplify(2*(x**4 - 6*x**2*y**2 + y**4) / p_**2)
    lhs = sp.expand(sp.cancel(p_**(4*K + 2) * (xC + 2) * Dt.subs(X, xC)))
    rhs = sp.expand(4 * A**2 * U * Ub)
    print("    (I1) p^%d (xC+2) Dt(xC) == 4 A^2 U Ubar:" % (4*K + 2), sp.expand(lhs - rhs) == 0)
    print("    (I2) p^2 (xC - 2) =", sp.factor(sp.cancel(p_**2*(xC - 2))), "; p^2 (xC + 2) =", sp.factor(sp.cancel(p_**2*(xC + 2))))
    print("    U Ubar real:", sp.expand(sp.im(sp.expand(U*Ub))) == 0, "; Dt(-2) =", Dt.subs(X, -2), "; Dt(2) =", Dt.subs(X, 2))
    # unit invariance: U(iX) = U(X)
    Ui = sp.expand((sp.I*Z)**(4*K) + (-sp.I*Zb)**(4*K) + (sp.I*Z)**(2*(K+m))*(-sp.I*Zb)**(2*(K-m)))
    print("    U(iX) == U(X):", sp.expand(Ui - U) == 0)
# trivial configurations: X = 1 (xC = 2), X = 1 + i (xC = -2); points (2, +-6), (-2, 0)
print("    trivial configurations: X = 1 gives xC = 2 (p = 1), X = 1+i gives xC = -2 (p = 2): the points (2, +-6) and (-2,0)")
print("# end")
