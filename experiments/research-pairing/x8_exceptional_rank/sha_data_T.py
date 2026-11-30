#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.
Twist side: E^(-1) = E(b, a), prime case, b = 7 (mod 8), (a/k) = +1 (Sel_2/E[2] of dimension 2 by Theorem B).
PARI's ellrank R (bound after its Cassels pairing) with (r, s) data."""
import sys, json
from math import gcd
import cypari2
from sympy import isprime
pari = cypari2.Pari(); pari.allocatemem(10**9)
RMAX = int(sys.argv[1])
for r in range(2, RMAX):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        a, b0, k = r*r + 2*r*s - s*s, r*r - 2*r*s - s*s, r*r + s*s
        b = abs(b0)
        if not (isprime(a) and isprime(b) and isprime(k)) or b % 8 != 7: continue
        if pow(a, (k - 1) // 2, k) != 1: continue
        E = pari.ellinit([0, b*b - a*a, 0, -a*a*b*b, 0])      # y^2 = x(x + b^2)(x - a^2)
        R = pari.ellrank(E)
        print(json.dumps({"r": r, "s": s, "R": int(R[1]), "S": int(R[2]), "lo": int(R[0]), "sign_b0": 1 if b0 > 0 else -1}), flush=True)
