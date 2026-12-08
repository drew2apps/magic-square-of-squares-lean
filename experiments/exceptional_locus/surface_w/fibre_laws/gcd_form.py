# Written with Claude (an AI model). Check of the elementary form of the pair classes: at integer points with
# (t1,t2) primitive, one of them even, C1 and C2 squares: kappa(Z1 Z2) = core(gcd(ab, t1 t2)); with C3, C4 squares:
# kappa(Z3 Z4) = core(gcd(s1 s2, t1^2 - t2^2)). kappa computed independently as core of 2(w+x) products (Lemma 1).
import sys
from math import gcd, isqrt
import cypari2
pari = cypari2.Pari()
core = lambda n: int(pari.core(abs(n)))
def issq(n): return n >= 0 and isqrt(n)**2 == n
def kap(x, y):  # x + iy with x^2 + y^2 a square: class 2(w + x) (w = +-sqrt, choose w + x != 0)
    w = isqrt(x*x + y*y)
    v = w + x if w + x != 0 else -w + x
    return core(2 * v)
nA = nB = badA = badB = 0
for r in range(2, 14):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
        for t1 in range(-400, 401):
            for t2 in range(1, 401):
                if gcd(t1, t2) != 1 or (t1 + t2) % 2 == 0 or t1 == 0: continue
                C1 = (a*t1)**2 + (b*t2)**2; C2 = (b*t1)**2 + (a*t2)**2
                if issq(C1) and issq(C2):
                    e = core(kap(a*t1, b*t2) * kap(b*t1, a*t2))
                    nA += 1; badA += e != core(gcd(a*b, t1*t2))
                X3, Y3, X4, Y4 = s1*(t1+t2), s2*(t1-t2), s1*(t1-t2), s2*(t1+t2)
                if issq(X3*X3 + Y3*Y3) and issq(X4*X4 + Y4*Y4):
                    f = core(kap(X3, Y3) * kap(X4, Y4))
                    nB += 1; badB += f != core(gcd(s1*s2, t1*t1 - t2*t2))
print('points on {C1,C2}:', nA, 'formula fails:', badA, '| points on {C3,C4}:', nB, 'formula fails:', badB)
# single-form test: kappa(x + iy) = core(g) * (1 if x/g odd else 2), g = gcd(x, y), for x^2 + y^2 a square
import random
rng = random.Random(5); n = bad = 0
while n < 20000:
    m, k, l = rng.randint(1, 3000), rng.randint(1, 3000), rng.randint(1, 50)
    x, y = l * (m*m - k*k), l * 2*m*k
    if rng.random() < 0.5: x, y = y, x
    if x == 0 or y == 0: continue
    g = gcd(x, y); n += 1
    bad += kap(x, y) != core(core(g) * (1 if (x // g) % 2 else 2))
print('single-form gcd formula: tested', n, 'fails', bad)
