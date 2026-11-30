#!/usr/bin/env python3
"""Written by an AI model (z45), not read by a person.
Theorem P, a check that does not use any Cassels-Tate pairing: on the smallest prime-case curves, the analytic rank
(PARI ellanalyticrank; numerical, so tier D) and points found by ellrank with effort 3.  In the non-exceptional
classes the law claims rank 0; analytic rank 0 there means L(E,1) != 0 numerically (rank 0 then by Kolyvagin).
In the exceptional classes the law claims only that the pairing is trivial; rank 2 found there confirms that."""
import sys, json, time
from math import gcd
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10 ** 9)
RMAX = int(sys.argv[1]); NMAX = float(sys.argv[2])
for r in range(2, RMAX + 1):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        a = r*r + 2*r*s - s*s; b0 = r*r - 2*r*s - s*s; b = abs(b0); k = r*r + s*s
        if b == 1 or not all(pari.isprime(x) for x in (a, b, k)): continue
        for side in ("E", "T"):
            if side == "E":
                if not (s % 2 == 1 and pari.kronecker(b, k) == 1): continue
                X = r + s; A, B = a, b
            else:
                if not (b % 8 == 7 and pari.kronecker(a, k) == 1): continue
                X = r - s if s % 2 else r + s; A, B = b, a
            pred = 0 if X % 16 in (7, 9, 11, 13) else 2
            E = pari.ellinit([0, A*A - B*B, 0, -A*A*B*B, 0])
            N = int(pari.ellglobalred(E)[0])
            if N > NMAX: 
                print(r, s, side, "skip N", N, flush=True); continue
            t0 = time.time()
            an = pari.ellanalyticrank(E)
            rk = pari.ellrank(E, 3)
            print(json.dumps(dict(r=r, s=s, side=side, X16=X % 16, pred=pred, N=N, anrank=int(an[0]),
                  Lderiv=float(an[1]), lo=int(rk[0]), R=int(rk[1]), t=round(time.time()-t0,1))), flush=True)
