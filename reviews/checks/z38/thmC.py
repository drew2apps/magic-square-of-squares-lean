# Written by an AI model (z38), not read by a person. Theorem C applied to all side families K <= 16 (own code),
# and the Theorem M(d) gcd criterion for K <= 30.
import sympy
z = sympy.Symbol('z')
def v(pr, x):
    c = 0
    while x % pr == 0: x //= pr; c += 1
    return c
nd = npos = 0; notcov = []; bad = []
for K in range(2, 31):
    for AL in range(1, K):
        g = K - AL
        for e1 in (1, -1):
            for e3 in (1, -1):
                P = sympy.Poly(e1*z**(2*K) + e3*z**(K+AL) + 1, z); Ps = sympy.Poly(z**(2*K) + e3*z**g + e1, z)
                G = sympy.gcd(P, Ps); d = G.degree()
                crit = (v(2, g) > v(2, AL) and v(3, AL) > v(3, g) and ((e3 == 1) == (v(2, g) == v(2, AL) + 1))) if e1 == -1 \
                       else (v(3, AL) > v(3, g) and (e3 == 1 or v(2, g) <= v(2, AL)))
                if crit != (d > 0): bad.append((K, AL, e1, e3))
                if K > 16 or d == 0: continue
                nd += 1
                Q, R = sympy.div(P, G.monic()); assert R.is_zero
                L1 = sum(abs(int(c)) for c in Q.all_coeffs())
                E = (8*g + d - 2*K) if e1 == 1 else (4*g + d - 2*K)
                c = 4*L1 if e1 == 1 else 2*L1
                if E <= 0: notcov.append((K, AL, e1, e3, d)); continue
                npos += 1
                if 5**E <= c: bad.append(("bound>=5", K, AL, e1, e3, E, c))
print("families K<=16 with d>=1:", nd, "positive exponent:", npos, "not covered:", notcov)
print("criterion/bound failures (K<=30):", bad)
