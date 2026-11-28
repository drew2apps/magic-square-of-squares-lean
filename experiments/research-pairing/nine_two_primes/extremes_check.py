#!/usr/bin/env python3
# Written by an AI model (N9), not read by a person.
"""Explains the extreme coefficients seen by the conductor's extreme2.py: for every case with k, l <= KMAX, compares
the lowest nonzero coefficient lo(Rz) of Rz = Res_w(P1/G, P2/G) with ResB = Res_w(P1(0,w), P2(0,w)).
Prints per (k, l): cases, cases with ResB != 0, among them how many have |lo(Rz)| = |ResB|, and |lo| = |hi|.
Ends with '# matches' against extremes_check_<KMAX>.txt."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import nine2 as N
pari, z, w = N.pari, N.z, N.w
K = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 3
lines = []
for k in range(1, K + 1):
    for l in range(1, K + 1):
        n = nz = eq = sym = 0
        for S1, S2, perm, signs in N.cases(k, l):
            P1, P2 = N.polys(k, l, perm, signs)
            G = pari.gcd(P1, P2)
            Rz = pari.polresultant(P1 / G, P2 / G, w)
            lo, hi = N.extremes(Rz, z)
            RB = int(pari.polresultant(pari.subst(P1, z, 0), pari.subst(P2, z, 0), w))
            n += 1; sym += abs(lo) == abs(hi)
            if RB != 0:
                nz += 1; eq += abs(lo) == abs(RB)
        line = 'k=%d l=%d cases=%d ResB_nonzero=%d lo_equals_ResB=%d lo_equals_hi=%d' % (k, l, n, nz, eq, sym)
        print(line, flush=True); lines.append(line)
ref = os.path.join(HERE, 'extremes_check_%d.txt' % K)
if '--write' in sys.argv: open(ref, 'w').write('\n'.join(lines) + '\n'); print('# wrote', ref)
elif os.path.exists(ref): assert open(ref).read().split('\n')[:-1] == lines; print('# matches')
