# Written with Claude (an AI model). Tier D. push2_aprime step 1: verify (*) and the gcd form, and the identities
# used in the decomposition of the e = 1 curve S2.
import sys, random
from math import gcd, isqrt
import sympy as sp
r, s, p, q = sp.symbols('r s p q', integer=True)
I = sp.I
tau = r + I*s; sig = p + I*q
s1 = sp.expand(sp.re(sp.expand(tau**2))); s2 = sp.expand(sp.im(sp.expand(tau**2)))
t1 = sp.expand(sp.re(sp.expand(sig**2))); t2 = sp.expand(sp.im(sp.expand(sig**2)))
a, b = s1 + s2, s1 - s2; N = r**2 + s**2
cs = sp.conjugate(sig).subs({sp.conjugate(p): p, sp.conjugate(q): q})
Z1 = a*t1 + I*b*t2; Z2 = b*t1 + I*a*t2
ok = []
ok.append(sp.expand(Z1 - (s1*sig**2 + s2*(p - I*q)**2)) == 0)
ok.append(sp.expand(Z2 - (s1*sig**2 - s2*(p - I*q)**2)) == 0)
F = s1**2*sig**4 - s2**2*(p - I*q)**4
ok.append(sp.expand(Z1*Z2 - F) == 0)
s4 = sp.expand(sig**4)
ok.append(sp.expand(F - (a*b*sp.re(s4) + I*N**2*sp.im(s4))) == 0)
# Z1 conj(Z2) = ab Wt - 4 i s1 s2 t1 t2
Z2b = b*t1 - I*a*t2
ok.append(sp.expand(Z1*Z2b - (a*b*(t1**2 + t2**2) - 4*I*s1*s2*t1*t2)) == 0)
ok.append(sp.expand(a*a*b*b + 4*s1*s1*s2*s2 - N**4) == 0)
ok.append(sp.expand(N**2 + 2*s1*s2 - a**2) == 0 and sp.expand(N**2 - 2*s1*s2 - b**2) == 0)
print('symbolic identities (Z1, Z2 in sigma; Z1Z2 = F = ab Re sigma^4 + i N^2 Im sigma^4; Z1 conj Z2; a^2b^2+4s1^2s2^2=N^4; N^2+-2s1s2):', ok)

def core(n):
    n = abs(n); c = 1
    for pp, e in sp.factorint(n).items():
        if e % 2: c *= pp
    return c
def is_gauss_square(x, y):
    # x + i y a square in Q(i)?  (x,y integers)
    w2 = x*x + y*y; w = isqrt(w2)
    if w*w != w2: return False
    if x == 0 and y == 0: return True
    for ww in (w, -w):
        v = 2*(ww + x)
        if v == 0: continue
        if isqrt(abs(v))**2 == abs(v): return True
        return False
    return False
# gcd form on random points of the subsystem {C1, C2 squares}? Those are rare; instead test the equivalence
# "e = 1 <=> Z1 Z2 Gaussian square" through kappa directly on random Gaussian z of square norm (gcd form of kappa),
# and the formula kappa(z) = core(g) * (2 if x/g even) on 20 random points z = c * w^2.
random.seed(1)
bad = 0
for _ in range(20):
    c = random.choice([1, 2, 3, 5, 6, 7, 10, 13, 14, 15, 17, 21, 26, 34])
    u, v = random.randint(-50, 50), random.randint(-50, 50)
    if u == v == 0: u = 1
    if random.random() < .5: x, y = c*(u*u - v*v), c*2*u*v
    else: x, y = -c*2*u*v, c*(u*u - v*v)   # i * c * w^2
    g = gcd(x, y); k = core(g) * (2 if (x//g) % 2 == 0 else 1)
    # expected class: c (if multiplied by 1) or 2c (multiplied by i = 2 mod squares)
    exp = core(c) if abs(x) == abs(c*(u*u - v*v)) and abs(y) == abs(c*2*u*v) and (u*u - v*v) != 0 and u*v != 0 and x == c*(u*u-v*v) else None
    sq = is_gauss_square(x, y)
    if sq != (k == 1): bad += 1
print('20 random kappa tests (Gaussian-square test vs gcd formula): failures', bad)
# (*) on 20 random (tau, sigma): e = 1 <=> F Gaussian square; compare with kappa via gcd form when C1, C2 squares fail
# (gcd form needs C1, C2 squares) -> instead check: F = Z1 Z2 and N(F) = C1 C2 numerically
bad = 0
for _ in range(20):
    rr = random.randint(2, 60); ss = random.randint(1, rr - 1); pp = random.randint(-99, 99); qq = random.randint(-99, 99)
    S1, S2 = rr*rr - ss*ss, 2*rr*ss; A, B = S1 + S2, S1 - S2; T1, T2 = pp*pp - qq*qq, 2*pp*qq
    z1 = complex(A*T1, B*T2); z2 = complex(B*T1, A*T2)
    Fx = A*B*(pp**4 - 6*pp*pp*qq*qq + qq**4) ; Fy = (rr*rr + ss*ss)**2 * (4*pp**3*qq - 4*pp*qq**3)
    zz = (A*T1 + 1j*B*T2) * (B*T1 + 1j*A*T2)
    # exact integer product
    ex = A*T1*B*T1 - B*T2*A*T2; ey = A*T1*A*T2 + B*T2*B*T1
    if (ex, ey) != (Fx, Fy): bad += 1
    C1 = A*A*T1*T1 + B*B*T2*T2; C2 = B*B*T1*T1 + A*A*T2*T2
    if ex*ex + ey*ey != C1*C2: bad += 1
print('20 random (tau, sigma): Z1 Z2 = ab Re sigma^4 + i N^2 Im sigma^4 and N = C1 C2: failures', bad)
