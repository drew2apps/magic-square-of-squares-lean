#!/usr/bin/env python3
"""Written by an AI model (z45), not read by a person.

Theorem P check (X8 R8), on curves X8 did not use (r >= RMIN).  Prime case: a, b, k prime.
 E side:  s odd and (b/k) = +1.  Law: rank E = 0 (pairing non-degenerate) iff (r + s) mod 16 in {7, 9, 11, 13};
          in the other classes the pairing is claimed trivial (PARI bound 2 expected).
 twist:   b = 7 (mod 8) and (a/k) = +1.  Law: rank E^(-1) = 0 iff X mod 16 in {7, 9, 11, 13},
          X = r - s (s odd), X = r + s (s even).
Records PARI ellrank [lo, R, s] for each curve; the lower bound lo counts independent points PARI found.
Usage: test_P.py RMIN RMAX MAXCURVES
"""
import sys, json, time
from math import gcd
import cypari2
pari = cypari2.Pari()
pari.allocatemem(10 ** 9)

def isp(x):
    return bool(pari.isprime(x))

def leg(a, p):
    return int(pari.kronecker(a, p))

def main():
    RMIN, RMAX, MAXC = map(int, sys.argv[1:4])
    out = open("test_P_%d_%d.jsonl" % (RMIN, RMAX), "w")
    stats = dict(E=0, E_agree=0, T=0, T_agree=0, E_exc_pts2=0, T_exc_pts2=0, E_exc=0, T_exc=0)
    t0 = time.time()
    nE = nT = 0
    for r in range(RMIN, RMAX + 1):
        for s in range(1, r):
            if gcd(r, s) != 1 or (r - s) % 2 == 0:
                continue
            a = r * r + 2 * r * s - s * s
            b0 = r * r - 2 * r * s - s * s
            b = abs(b0); k = r * r + s * s
            if b == 1 or not (isp(a) and isp(b) and isp(k)):
                continue
            for side in ("E", "T"):
                if side == "E":
                    if not (s % 2 == 1 and leg(b, k) == 1) or nE >= MAXC:
                        continue
                    X = r + s
                    A, B = a, b
                else:
                    if not (b % 8 == 7 and leg(a, k) == 1) or nT >= MAXC:
                        continue
                    X = r - s if s % 2 else r + s
                    A, B = b, a
                pred = 0 if X % 16 in (7, 9, 11, 13) else 2
                E = pari.ellinit([0, A * A - B * B, 0, -A * A * B * B, 0])
                t1 = time.time()
                rk = pari.ellrank(E)
                lo, hi, sh = int(rk[0]), int(rk[1]), int(rk[2])
                rec = dict(r=r, s=s, side=side, X16=X % 16, pred=pred, lo=lo, R=hi, sha=sh,
                           t=round(time.time() - t1, 2))
                out.write(json.dumps(rec) + "\n"); out.flush()
                stats[side] += 1
                stats[side + "_agree"] += (hi == pred)
                if pred == 2:
                    stats[side + "_exc"] += 1
                    stats[side + "_exc_pts2"] += (lo == 2)
                if hi != pred:
                    print("DISAGREE", rec, flush=True)
                if side == "E": nE += 1
                else: nT += 1
        if nE >= MAXC and nT >= MAXC:
            break
    print("RMIN", RMIN, "RMAX", RMAX, "last r", r, stats, "time %.0fs" % (time.time() - t0), flush=True)

if __name__ == "__main__":
    main()
