"""Written by an AI model (z50), not read by a person.
z50: check of the refined strong conditions used for the symmetric family: Im A^{2k} = 2 s c U_{k-1}(c^2 - s^2)
(symbolic, k = 4..6), and, over F_p (p = 3, 7, 11, 19, 23), for every (P, S) in T(F_p)^2 and every sign pattern:
relation(Z, W) == 2c * reduced (equal signs) resp. 2s * reduced (opposite signs)."""
import sympy as sp
print("Written by an AI model (z50), not read by a person.")
c, s = sp.symbols('c s', real=True)
for k in (4, 5, 6):
    A = c + sp.I * s
    lhs = sp.im(sp.expand(A**(2*k)))
    U = sp.chebyshevu(k - 1, c**2 - s**2)
    diff = sp.expand(lhs - 2*s*c*U)
    rem = sp.rem(sp.Poly(diff, s), sp.Poly(s**2 + c**2 - 1, s))
    print(f"k={k}: Im A^2k - 2 s c U_(k-1)(c^2-s^2) is divisible by c^2 + s^2 - 1 (remainder {rem.as_expr()}), so the identity holds on the circle")
def run(p, k):
    T = [(a, b) for a in range(p) for b in range(p) if (a*a + b*b) % p == 1]
    mul = lambda u, v: ((u[0]*v[0] - u[1]*v[1]) % p, (u[0]*v[1] + u[1]*v[0]) % p)
    inv = lambda u: (u[0], (-u[1]) % p)
    def pw(u, m):
        if m < 0:
            u, m = inv(u), -m
        r = (1, 0)
        for _ in range(m):
            r = mul(r, u)
        return r
    def U(m, y):
        a, b = 1, 2*y % p
        if m == 0: return 1
        for _ in range(m - 1):
            a, b = b, (2*y*b - a) % p
        return b
    bad = 0
    for e2 in (1, -1):
        for e3 in (1, -1):
            for P in T:
                for S in T:
                    Z, W = mul(P, P), mul(S, S)
                    rel = (mul(pw(Z, k), pw(W, k))[1] + e2*mul(pw(Z, k), pw(W, -(k-1)))[1] + e3*mul(pw(Z, k-1), pw(W, -k))[1]) % p
                    A = mul(P, S); B = mul(P, inv(S)); cc, ss = A; Bn = pw(B, 2*k - 1)
                    if e2 == e3:
                        red = (ss*U(k-1, (cc*cc - ss*ss) % p) + e2*Bn[1]) % p
                        ok = rel == (2*cc*red) % p
                    else:
                        red = (cc*U(k-1, (cc*cc - ss*ss) % p) + e2*Bn[0]) % p
                        ok = rel == (2*ss*red) % p
                    bad += not ok
    return bad, len(T)
for p in (3, 7, 11, 19, 23):
    for k in (4, 5, 6):
        bad, n = run(p, k)
        print(f"p={p} k={k}: |T(F_p)| = {n}; mismatches of relation vs 2c/2s * reduced over all 4 x {n}^2 cases: {bad}")
