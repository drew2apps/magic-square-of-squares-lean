"""Written by an AI model (z41), not read by a person.
Compares, for X^N - s Y^N, N even <= 48, s = +-1, the multiset of (degree, sum of |coefficients|) of the factors over
Q(i): round 12's formula (cyc7.factors_binomial: phi(d) or phi(d)/2, L1 of Phi_(odd part of d)) against PARI
nffactor (z41lib.factors).  Run with the round-12 folder on the path:  python3 -I factor_table_check.py RP_DIR"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); sys.path.insert(0, sys.argv[1])
import z41lib as Z, cyc7
bad = 0; n = 0
for N in range(2, 49, 2):
    for s in (1, -1):
        theirs = sorted((deg, L) for _, deg, L in cyc7.factors_binomial(N, s))
        mine = sorted((d, L) for d, L, F, c in Z.factors(N, s))
        n += 1; bad += theirs != mine
        if theirs != mine: print("DIFF", N, s, theirs, mine)
print("binomials", n, "differences", bad)
print("# matches" if bad == 0 else "# DIFFERS")
