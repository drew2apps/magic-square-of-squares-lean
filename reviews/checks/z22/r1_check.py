"""Written by an AI model (z22), not read by a person.
Tests (exact integer arithmetic) of Lemma R1 of reports/z22.md: if the hypotenuse c has at most one prime factor
p = 1 mod 4, no three Pythagorean triangles with hypotenuse c have 2*areas X1 + X2 = X3 (X1 = X2 allowed); equivalently
no seven-square configuration e^2, e^2 +- a, e^2 +- b, e^2 +- (a+b) (a, b, a+b != 0) has e = c.
The proof is the written argument; this only tests its ingredients and its conclusion:
 (i)  every triangle with hypotenuse c = m p^k (m composed of 2 and primes = 3 mod 4) is z = m*u*pi^al*pibar^(2k-al),
      al != k; its X = |Im z^2| has v_p(X) = 2 min(al, 2k-al) and depends only on min(al, 2k-al) (k distinct values);
 (ii) no X1 + X2 = X3 among them;
 (iii) on the unit circle: y = g^2/(2e^2) = +-i * rho^n with n even, rho = pi/pibar (e = p^k);
 (iv) against brute force for c <= 3000 (independent enumeration of legs).
 (v)  forged input: the same test on c = 5*13*17 style hypotenuses with two primes = 1 mod 4 is not claimed and is
      only reported (counts of triangles), to show the test is not vacuous.
Usage: python3 -I r1_check.py"""
from math import isqrt
from fractions import Fraction as Fr
from sympy import primerange, factorint

def two_sq(p):
    for u in range(1, isqrt(p) + 1):
        v = isqrt(p - u*u)
        if u*u + v*v == p: return (u, v)
def mul(z, w): return (z[0]*w[0] - z[1]*w[1], z[0]*w[1] + z[1]*w[0])
def pw(z, k):
    r = (1, 0)
    for _ in range(k): r = mul(r, z)
    return r
def vp(n, p):
    n = abs(n); v = 0
    while n % p == 0: n //= p; v += 1
    return v

ok = True; ntests = 0
for p in primerange(5, 400):
    if p % 4 != 1: continue
    pi = two_sq(p); pib = (pi[0], -pi[1])
    K = 14 if p < 50 else (8 if p < 200 else 5)
    for m in (1, 2, 3, 4, 6, 7, 9, 11, 12, 21):
        for k in range(1, K + 1):
            c = m * p**k
            byj = {}
            Xs = set()
            for al in range(2*k + 1):
                if al == k: continue
                z = mul(pw(pi, al), pw(pib, 2*k - al)); z = (m*z[0], m*z[1])
                A, B = abs(z[0]), abs(z[1])
                assert A*A + B*B == c*c and A > 0 and B > 0
                X = 2*A*B
                j = min(al, 2*k - al)
                ok &= vp(X, p) == 2*j
                byj.setdefault(j, set()).add(X); Xs.add(X)
            ok &= all(len(s) == 1 for s in byj.values()) and len(Xs) == k
            L = sorted(Xs)
            for i, x1 in enumerate(L):
                for x2 in L[i:]:
                    if x1 + x2 in Xs: ok = False; print('HIT', c, x1, x2)
            ntests += 1
print('(i),(ii) hypotenuses m*p^k tested:', ntests, 'ok' if ok else 'FAIL')
# (iii) unit-circle form for e = p^k
ok3 = True; n3 = 0
for p in (5, 13, 17, 29, 37, 41):
    pi = two_sq(p); pib = (pi[0], -pi[1])
    rho = (Fr(pi[0]**2 - pi[1]**2, p), Fr(2*pi[0]*pi[1], p))     # pi/pibar = pi^2/p
    def rpow(n):
        if n >= 0: r = (Fr(1), Fr(0)); base = rho
        else: r = (Fr(1), Fr(0)); base = (rho[0], -rho[1]); n = -n
        for _ in range(n): r = (r[0]*base[0] - r[1]*base[1], r[0]*base[1] + r[1]*base[0])
        return r
    for k in range(1, 7):
        e = p**k; N = 2*e*e
        if e > 200000: break
        for s in range(0, isqrt(N) + 1):
            t2 = N - s*s; t = isqrt(t2)
            if t*t != t2: continue
            for (S, T) in ((s, t), (-s, t)):
                g2 = (T*T - S*S, 2*S*T)
                y = (Fr(g2[0], N), Fr(g2[1], N))
                found = False
                for n in range(-2*k, 2*k + 1):
                    r = rpow(n)
                    for eps in ((0, 1), (0, -1)):
                        cand = (eps[0]*r[0] - eps[1]*r[1], eps[0]*r[1] + eps[1]*r[0])
                        if cand == y: found = (n % 2 == 0)
                ok3 &= found; n3 += 1
print('(iii) y = +-i rho^(even n) on', n3, 'points:', 'ok' if ok3 else 'FAIL')
# (iv) brute force for c <= 3000: all legs, X1 + X2 = X3, restricted to c with <= 1 prime = 1 mod 4
ok4 = True; n4 = 0
for c in range(1, 3001):
    f = factorint(c)
    if sum(1 for q in f if q % 4 == 1) > 1: continue
    Xs = set()
    for A in range(1, c):
        B2 = c*c - A*A; B = isqrt(B2)
        if B*B == B2 and B > 0: Xs.add(2*A*B)
    L = sorted(Xs); n4 += 1
    for i, x1 in enumerate(L):
        for x2 in L[i:]:
            if x1 + x2 in Xs: ok4 = False; print('HIT', c)
print('(iv) brute force, c <= 3000 with at most one prime = 1 mod 4:', n4, 'hypotenuses', 'ok' if ok4 else 'FAIL')
# (v) not vacuous: number of distinct X for some hypotenuses with two primes = 1 mod 4
for c in (65, 325, 1105, 5525):
    Xs = set()
    for A in range(1, c):
        B2 = c*c - A*A; B = isqrt(B2)
        if B*B == B2 and B > 0: Xs.add(2*A*B)
    print('(v) c = %d: %d distinct 2*areas (not covered by Lemma R1)' % (c, len(Xs)))
print('# matches' if ok and ok3 and ok4 else '# DIFFERS')
