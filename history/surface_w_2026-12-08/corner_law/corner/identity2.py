# Written with Claude (an AI model). N(rho) == N(h_prim) mod squares, on all pairs of Gaussian integers of norm e^2.
import random, sys
sys.path.insert(0, '.')
from math import isqrt
from fractions import Fraction as Fr
def gmul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def ggcd(a, b):
    while b != (0, 0):
        N = b[0]**2+b[1]**2; num = gmul(a, (b[0], -b[1]))
        q = (round(Fr(num[0], N)), round(Fr(num[1], N))); qb = gmul(q, b)
        a, b = b, (a[0]-qb[0], a[1]-qb[1])
    return a
def gdiv(a, b):
    N = b[0]**2+b[1]**2; num = gmul(a, (b[0], -b[1])); assert num[0] % N == 0 and num[1] % N == 0
    return (num[0]//N, num[1]//N)
def core(n):
    out = 1; p = 2
    while p*p <= n:
        while n % (p*p) == 0: n //= p*p
        if n % p == 0: out *= p; n //= p
        p += 1
    return out*n
tested = bad = 0
for e in [65, 85, 145, 185, 205, 221, 325, 377, 425, 481, 493, 533, 1105, 1625, 2405, 5525]:
    reps = [(x, y) for x in range(-e, e+1) for y in [isqrt(e*e-x*x)] if x*x+y*y == e*e]
    reps += [(x, -y) for (x, y) in reps if y != 0]
    for A in reps:
        for B in reps:
            h = ggcd(A, B); rho = gdiv(A, h); gh = ggcd(h, (h[0], -h[1])); hp = gdiv(h, gh)
            c1 = core(rho[0]**2+rho[1]**2); c2 = core(hp[0]**2+hp[1]**2)
            c1o = c1 // 2 if c1 % 2 == 0 else c1; c2o = c2 // 2 if c2 % 2 == 0 else c2
            tested += 1; bad += (c1o != c2o)
print('pairs', tested, 'odd parts of N(rho), N(h_prim) differ:', bad)
