# Written with Claude (an AI model). Tier D. push3_cong: the "transposed" curve. For FIXED sigma (t = sigma^2 = t1 + i t2,
# a = t1 + t2, b = t1 - t2) the same equation Z1 Z2 = g gamma^2, read as a curve in (U, V) = (tau, conj tau), is
#   C_g(sigma): g y^2 = Z1 Z2 = (1/4) ((1-i) b U^2 + (1+i) a V^2) ((1+i) a U^2 + (1-i) b V^2)
# (Z1 = ((1-i) b tau^2 + (1+i) a conj(tau)^2)/2, Z2 = ((1+i) a tau^2 + (1-i) b conj(tau)^2)/2). Claim: over Q(i),
# Jac C_g(sigma) is isogenous to F^{(g)}: y^2 = x (x - g b^2)(x + g a^2) (base change of a curve over Q).
# Checks: (1) the factorisations (sympy); (2) #C_g(F_p) = #F^{(g)}(F_p) at split p (i -> sqrt(-1) mod p).
import math, random, sympy as sp, cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
U, V, r, s, p, q = sp.symbols('U V r s p q')
I = sp.I
tau = r + I*s; taub = r - I*s; sig = p + I*q; sigb = p - I*q
s1 = sp.expand((tau**2 + taub**2)/2); s2 = sp.expand((tau**2 - taub**2)/(2*I))
t1 = p*p - q*q; t2 = 2*p*q; a = t1 + t2; b = t1 - t2
Z1 = s1*sig**2 + s2*sigb**2; Z2 = s1*sig**2 - s2*sigb**2
Z1f = ((1 - I)*b*tau**2 + (1 + I)*a*taub**2)/2; Z2f = ((1 + I)*a*tau**2 + (1 - I)*b*taub**2)/2
print('Z1 factor form:', sp.expand(Z1 - Z1f) == 0, ' Z2 factor form:', sp.expand(Z2 - Z2f) == 0)
def leg(x, P): x %= P; return 0 if x == 0 else (1 if pow(x, (P-1)//2, P) == 1 else -1)
primes = [P for P in range(13, 300) if P % 4 == 1 and int(pari.isprime(P))]
random.seed(2); ok = bad = 0
for trial in range(40):
    while True:
        pp, qq = random.randint(2, 40), random.randint(1, 39)
        if pp > qq and math.gcd(pp, qq) == 1 and (pp - qq) % 2 == 1: break
    T1, T2 = pp*pp - qq*qq, 2*pp*qq; A, B = T1 + T2, T1 - T2
    for g in [1, 2, 3, 7, 17, 23, 89, 161]:
        E = pari.ellinit([0, g*(A*A - B*B), 0, -g*g*A*A*B*B, 0])   # x(x - g b^2)(x + g a^2)
        for P in primes:
            if (2*g*A*B*T1*T2*(T1*T1 + T2*T2)) % P == 0: continue
            iota = next(x for x in range(P) if (x*x + 1) % P == 0)
            al = (1 - iota)*B % P; be = (1 + iota)*A % P   # factors: (al U^2 + be V^2)(be U^2 + al V^2)/4
            inv4 = pow(4, P - 2, P)
            cnt = 1 + leg(g*al*be*inv4, P)  # V = 0 : g y^2 = al*be/4 U^4
            for u in range(P):
                u2 = u*u % P
                cnt += 1 + leg(g*(al*u2 + be)*(be*u2 + al)*inv4, P)
            if cnt == P + 1 - int(pari.ellap(E, P)): ok += 1
            else: bad += 1
print('point counts #C_g(F_p) = #F^(g)(F_p):', ok, 'agree,', bad, 'disagree')
