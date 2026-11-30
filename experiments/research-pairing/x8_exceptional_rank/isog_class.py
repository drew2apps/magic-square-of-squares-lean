#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.
Full 2-Selmer rank (PARI ellrank: R + s) of E, E/<T1>, E/<T2>, E/<T3> for E = E(a, b) and E(b, a):
does a curve of the 2-isogeny class have a smaller 2-Selmer group than E itself (where it is the Redei bound)?"""
import sys, json
from math import gcd
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
def sel_class(a, b):
    out = []
    for e in (None, 0, -a*a, b*b):
        if e is None:
            A, B = a*a - b*b, -a*a*b*b
        else:
            roots = [0 - e, -a*a - e, b*b - e]
            o = [x for x in roots if x != 0]
            A0, B0 = -(o[0] + o[1]), o[0] * o[1]
            A, B = -2 * A0, A0 * A0 - 4 * B0          # the 2-isogenous curve
        E = pari.ellinit([0, A, 0, B, 0])
        R = pari.ellrank(E)
        out.append((int(R[1]) + int(R[2]), int(R[1])))   # (Selmer rank, PARI's bound after its pairing)
    return out
MMAX = int(sys.argv[1])
for r in range(2, 200):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        m, n = r*r - s*s, 2*r*s
        if max(m, n) > MMAX: continue
        a, b = r*r + 2*r*s - s*s, abs(r*r - 2*r*s - s*s)
        print(json.dumps({"r": r, "s": s, "E": sel_class(a, b), "T": sel_class(b, a)}), flush=True)
