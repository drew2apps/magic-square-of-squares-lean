#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.
Test of the local conditions of Theorem B on genuine rational points (the inclusions used for the rank bound, R7):
for E = E(a, b) and E(b, a), r <= RMAX, take the points PARI's ellrank finds, form P = sum c_i G_i + T (|c_i| <= 2, T in E[2]),
and check that kappa(P) = (x, x + a^2) mod squares satisfies: d2 > 0; d1 odd, = +-1 mod 8; odd part of d2 = 1 mod 4;
p | k: p !| d1, (d1/p) = 1;  p | b: p !| d2, (d2/p) = 1;  p | a, p = 1 (8): v_p(d1) = v_p(d2) mod 2 and (unit part of d1 d2 / p) = 1;
p | a, p = 7 (8): p !| d1 d2."""
import sys, itertools
from fractions import Fraction
from math import gcd
import cypari2
from sympy import factorint
pari = cypari2.Pari(); pari.allocatemem(10**9)
def sqf(q):
    q = Fraction(q); n = q.numerator * q.denominator
    sgn = -1 if n < 0 else 1
    out = sgn
    for p, e in factorint(abs(n)).items():
        if e % 2: out *= p
    return out
def leg(x, p):
    x %= p
    return 1 if pow(x, (p - 1) // 2, p) == 1 else -1
def vp(n, p):
    c = 0
    while n % p == 0: n //= p; c += 1
    return c
def check(a, b, k, x):
    d1, d2 = sqf(x), sqf(x + a * a)
    ok = d2 > 0 and d1 % 2 != 0 and (d1 % 8 in (1, 7)) and ((d2 // 2 ** vp(abs(d2), 2)) % 4 == 1)
    for p in factorint(k):
        ok &= d1 % p != 0 and leg(d1, p) == 1
    for p in factorint(b) if b > 1 else {}:
        ok &= d2 % p != 0 and leg(d2, p) == 1
    for p in factorint(a):
        if p % 8 == 1:
            e = d1 * d2
            ok &= vp(abs(d1), p) == vp(abs(d2), p) and leg(e // p ** vp(abs(e), p), p) == 1
        else:
            ok &= d1 % p != 0 and d2 % p != 0
    return ok
RMAX = int(sys.argv[1]); npts = bad = curves = 0
for r in range(2, RMAX + 1):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        A_, B_, K = r*r + 2*r*s - s*s, abs(r*r - 2*r*s - s*s), r*r + s*s
        for (a, b) in ((A_, B_), (B_, A_)):
            E = pari.ellinit([0, a*a - b*b, 0, -a*a*b*b, 0])
            res = pari.ellrank(E)
            gens = list(res[3])
            if not gens: continue
            curves += 1
            tors = [[0], [0, 0], [-a*a, 0], [b*b, 0]]
            for cs in itertools.product(range(-2, 3), repeat=min(len(gens), 2)):
                if all(c == 0 for c in cs): continue
                P = [0]
                for c, G in zip(cs, gens):
                    P = pari.elladd(E, P, pari.ellmul(E, G, c))
                for T in tors:
                    Q = pari.elladd(E, P, T)
                    if len(Q) == 1: continue
                    x = Fraction(str(Q[0]))
                    if x in (0, -a*a, b*b): continue
                    npts += 1
                    if not check(a, b, K, x):
                        bad += 1; print("VIOLATION", r, s, a, b, x)
print("curves with points", curves, "points tested", npts, "violations", bad)
# negative control: random rationals x that are not abscissae of rational points must often violate the conditions
import random
rnd = random.Random(1); neg = viol = 0
for _ in range(2000):
    r = rnd.randint(3, 30); s = rnd.randint(1, r - 1)
    if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
    a, b, k = r*r + 2*r*s - s*s, abs(r*r - 2*r*s - s*s), r*r + s*s
    x = Fraction(rnd.randint(-10**4, 10**4), rnd.randint(1, 50) ** 2)
    if x in (0, -a*a, b*b): continue
    neg += 1; viol += not check(a, b, k, x)
print("negative control: random x", neg, "violating", viol)
