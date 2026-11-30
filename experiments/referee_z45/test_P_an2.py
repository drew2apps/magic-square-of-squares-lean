#!/usr/bin/env python3
"""Written by an AI model (z45), not read by a person.
Extension of test_P_an.py + test_P_sha.py to 46 < r <= RMAX with conductor <= NMAX: analytic rank, analytic #Sha
(L(E,1)/ellbsd) when the analytic rank is 0, and points (ellrank effort 2) when it is 2.  Tier D (numerical BSD)."""
import sys, json, time
from math import gcd
import cypari2
pari = cypari2.Pari(); pari.allocatemem(3 * 10 ** 9)
RMIN, RMAX, NMAX = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
for r in range(RMIN, RMAX + 1):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        a = r*r + 2*r*s - s*s; b = abs(r*r - 2*r*s - s*s); k = r*r + s*s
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
            if N > NMAX: continue
            t0 = time.time()
            an = pari.ellanalyticrank(E); ar = int(an[0])
            rec = dict(r=r, s=s, side=side, X16=X % 16, pred=pred, N=N, anrank=ar)
            if ar == 0:
                S = float(pari.lfun(E, 1) / pari.ellbsd(E)); Si = round(S); v = 0
                while Si and Si % 2 == 0: Si //= 2; v += 1
                rec.update(sha_an=round(S, 6), sha2=v, consistent=(v == 2) if pred == 0 else (v >= 4))
            else:
                rk = pari.ellrank(E, 2); rec.update(lo=int(rk[0]), R=int(rk[1]), consistent=(pred == 2))
            rec["t"] = round(time.time() - t0, 1)
            print(json.dumps(rec), flush=True)
