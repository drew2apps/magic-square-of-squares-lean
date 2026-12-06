#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.
Generalising (A): for every delta in Cand(m, n) the class of Q_b at a solution is d = sqf(2 m n delta) (R4), and a solution
of that class is a K-point of Y^2 = d Q_b(s), Jacobian E^(d): y^2 = x(x + d a^2)(x - d b^2).  If for every delta one of E^(d),
E^(-d) has rank 0 (and, for d != 1, no rational 3-torsion), the second descent closes the ratio without the local step.
Measured here with the Redei bound for d = 1 and the sampled full 2-descent (indep_rank.full_two_descent) for d != 1;
PARI only for comparison.  Square-type ratios m <= MMAX."""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys
from math import gcd
sys.path.insert(0, str(_I16A_HERE)); sys.path.insert(0, str(_I16A_ROOT)+"/scripts/census/second_descent")
sys.path.insert(0, str(_I16A_ROOT)+"/experiments/local_laws_and_pairings/good_prime_mechanism")
import indep_rank as IR, redei as R, theorem_e as TE
MMAX = int(sys.argv[1]); c = dict(total=0, A=0, AB=0, multi=0, multi_B1=0, multi_closed=0)
closed_extra = []
for r in range(2, 400):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        m, n = r*r - s*s, 2*r*s
        M, N = max(m, n), min(m, n)
        if M > MMAX: continue
        a, b, k = r*r + 2*r*s - s*s, abs(r*r - 2*r*s - s*s), r*r + s*s
        C = TE.cand(M, N); c["total"] += 1
        B1 = R.redei_dim(a, b, k) == 2 or R.redei_dim(b, a, k) == 2
        if len(C) == 1:
            c["A"] += 1; c["AB"] += B1; continue
        c["multi"] += 1
        if not B1: continue
        c["multi_B1"] += 1
        ok = True
        for delta in C:
            d = TE.sqf(2 * M * N * delta)
            if d == 1: continue
            if not any(IR.full_two_descent((0, -dd*a*a, dd*b*b))[0] == 2 for dd in (d, -d)):
                ok = False; break
        if ok:
            c["multi_closed"] += 1; closed_extra.append((M, N, len(C)))
print("MMAX", MMAX, c)
print("closed by twists (need a 3-torsion check per twist):", closed_extra[:30])
