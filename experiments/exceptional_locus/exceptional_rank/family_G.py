#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.
(A') via Theorem G of the repository (PAIRING_CONJECTURE.md C4; tier C, conditional on formula (3) of note4, i.e. Cassels'
formula; reviewed z23): a solution has delta08 in Cand(m, n) AND in the radical R of Theta on S'(E_08).  So if
Cand ∩ R = {sqf(2mn)}, the class of Q_b at every solution is 1, as under (A).  Uses famlib.crit_side (repository, unchanged).
Counts square-type ratios m <= MMAX with (A), (A'), and (A') with (B) (Redei), and checks sqf(2mn) in Cand ∩ R always."""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys
from math import gcd
sys.path.insert(0, str(_I16A_HERE))
sys.path.insert(0, str(_I16A_ROOT)+"/experiments/local_laws_and_pairings/pairing_conjecture")
sys.path.insert(0, str(_I16A_ROOT)+"/experiments/local_laws_and_pairings/good_prime_mechanism")
import famlib as FL, theorem_e as TE, redei as R
MMAX = int(sys.argv[1]); c = dict(total=0, A=0, Aprime=0, AB=0, ApB=0, ApB_not_AB=0); new = []
for r in range(2, 400):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        m, n = r*r - s*s, 2*r*s; M, N = max(m, n), min(m, n)
        if M > MMAX: continue
        a, b, k = r*r + 2*r*s - s*s, abs(r*r - 2*r*s - s*s), r*r + s*s
        c["total"] += 1
        deg = TE.sqf(2 * M * N)
        C = TE.cand(M, N)
        assert sorted(FL.candidates(M, N)) == sorted(C), (M, N)
        _, cc, rad = FL.crit_side(M, N)
        assert deg in rad, ("degenerate class not in the radical", M, N, rad)
        A = C == [deg]; Ap = rad == [deg]
        B = R.redei_dim(a, b, k) == 2 or R.redei_dim(b, a, k) == 2
        c["A"] += A; c["Aprime"] += Ap; c["AB"] += A and B; c["ApB"] += Ap and B
        if Ap and B and not A: c["ApB_not_AB"] += 1; new.append((M, N))
print("MMAX", MMAX, c)
print("new by (A'):", new[:40])
