#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.
Prime case, s odd, (b/k) = +1, where Sel_2(E)/E[2] has dimension 2 (Theorem B).  Record PARI's ellrank on E
(R = its bound after the Cassels pairing, s = what the pairing removed) and quartic-symbol data, to look for a
law for the pairing."""
import sys, json
from math import gcd
import cypari2
from sympy import isprime
pari = cypari2.Pari(); pari.allocatemem(10**9)
def q4(x, p):   # quartic symbol of x mod p (p = 1 mod 4, x a QR mod p): +1 / -1
    return 1 if pow(x % p, (p - 1) // 4, p) == 1 else -1
RMAX = int(sys.argv[1])
for r in range(2, RMAX):
    for s in range(1, r, 2):
        if gcd(r, s) != 1 or r % 2: continue
        a, b0, k = r*r + 2*r*s - s*s, r*r - 2*r*s - s*s, r*r + s*s
        b = abs(b0)
        if not (isprime(a) and isprime(b) and isprime(k)): continue
        if pow(b, (k - 1) // 2, k) != 1: continue        # (b/k) = +1 only
        E = pari.ellinit([0, a*a - b*b, 0, -a*a*b*b, 0])
        R = pari.ellrank(E)
        d = {"r": r, "s": s, "R": int(R[1]), "S": int(R[2]), "lo": int(R[0]), "b_mod8": b % 8, "k_mod8": k % 8, "sign_b0": 1 if b0 > 0 else -1,
             "q4_b_k": q4(b, k), "q4_2_k": q4(2, k) if k % 8 == 1 else 0, "q4_a_k": q4(a, k) if pow(a, (k-1)//2, k) == 1 else 0,
             "q4_k_b": q4(k, b) if b % 8 == 1 and pow(k, (b-1)//2, b) == 1 else 0}
        print(json.dumps(d), flush=True)
