# Written with Claude (an AI model). Tier D. Check of the Weierstrass reduction of the pair classes:
#  E12: y^2 = C1 C2 (quartic in x = t1/t2) -> E12w: Y^2 = X(X + A^2)(X + C^2), X = A (y + Xq)/2, Xq = A (x^2 - 1),
#        A = s1^2 - s2^2 = ab, C = N^2; then e = kappa(Z1 Z2) = class of 2(y + Xq) = A * X (mod +-squares), g_A = X.
#  E34: y^2 = C3 C4 -> E34w: Y^2 = X(X - B^2)(X + A^2), B = 2 s1 s2, X = (N^2 (y + N^2 x^2) + N^4 - 2A^2)/2;
#        f = kappa(Z3 Z4) = class of 2(y + Xq) = class of X (mod +-squares), g_B = X.
# Test: (1) mod random primes p, at random F_p points of the quartics, the image X satisfies "RHS is a square";
# (2) exact rational points of the quartics (small search): the classes agree.
import random, sys
from math import gcd, isqrt
import cypari2
pari = cypari2.Pari()
def core(n):
    n = abs(n); c = 1
    if n == 0: return 0
    f = pari.factor(n)
    for p, e in zip(f[0], f[1]):
        if int(e) % 2: c *= int(p)
    return c
def params(r, s):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
    return s1, s2, a, b, N
def issq_mod(v, p): v %= p; return v == 0 or pow(v, (p-1)//2, p) == 1
def sqrt_mod(v, p): return int(pari.lift(pari.sqrt(pari.Mod(v, p))))
bad = 0; tests = 0
random.seed(1)
for (r, s) in [(9,4),(12,1),(19,16),(22,19),(24,7),(40,13),(101,50)]:
    s1, s2, a, b, N = params(r, s); A = a*b; B = 2*s1*s2; C = N*N
    for p in [10007, 10009, 100003]:
        for _ in range(200):
            x = random.randrange(p)
            Q12 = (a*a*x*x + b*b) * (b*b*x*x + a*a) % p
            Q34 = ((N*N*(x*x+1))**2 - 4*A*A*x*x) % p
            assert (Q34 - (N**2*(x*x+1) + 2*A*x)*(N**2*(x*x+1) - 2*A*x)) % p == 0
            if issq_mod(Q12, p):
                y = sqrt_mod(Q12, p); X = A*(y + A*(x*x-1)) * pow(2, -1, p) % p
                tests += 1; bad += not issq_mod(X*(X + A*A)*(X + C*C), p)
            if issq_mod(Q34, p):
                y = sqrt_mod(Q34, p); X = (N*N*(y + N*N*x*x) + N**4 - 2*A*A) * pow(2, -1, p) % p
                tests += 1; bad += not issq_mod(X*(X - B*B)*(X + A*A), p)
print('mod-p image tests', tests, 'failures', bad)
# exact small points
cnt = 0; badc = 0
for (r, s) in [(9,4),(12,1),(19,16),(22,19),(2,1),(4,1),(5,2),(8,7)]:
    s1, s2, a, b, N = params(r, s); A = a*b; B = 2*s1*s2; C = N*N
    for v in range(1, 150):
        for u in range(-150, 151):
            if gcd(u, v) != 1: continue
            for which in (12, 34):
                if which == 12: Q = (a*a*u*u + b*b*v*v) * (b*b*u*u + a*a*v*v)
                else: Q = (N*N*(u*u+v*v))**2 - 4*A*A*u*u*v*v
                y = isqrt(Q)
                if y*y != Q: continue
                for yy in (y, -y):
                    Xq = A*(u*u - v*v)
                    if yy + Xq == 0: continue
                    cls = core(2*(yy + Xq))
                    if which == 12:
                        Xn = A*(yy + Xq)   # = 2 v^2 X_E (homogenised: x = u/v, y -> y/v^2)
                        # X_E = A (y/v^2 + Xq/v^2)/2 ; class of X_E = class of 2 A (yy+Xq) ; e = A * X_E
                        XE = pari(f'{A}*({yy}+{Xq})/(2*{v*v})')
                        ok = pari(f'issquare({XE}*({XE}+{A*A})*({XE}+{C*C}))')
                        clsE = core(int(pari.numerator(XE)) * int(pari.denominator(XE)))
                        good = bool(ok) and core(A*clsE) == cls
                    else:
                        XE = pari(f'({N*N}*({yy}+{N*N*u*u})/{v*v} + {N**4 - 2*A*A})/2')
                        ok = pari(f'issquare({XE}*({XE}-{B*B})*({XE}+{A*A}))')
                        clsE = core(int(pari.numerator(XE)) * int(pari.denominator(XE)))
                        good = bool(ok) and clsE == cls
                    cnt += 1; badc += not good
                    if not good: print('FAIL', r, s, which, u, v, yy, cls, XE)
print('exact quartic points', cnt, 'failures', badc)
