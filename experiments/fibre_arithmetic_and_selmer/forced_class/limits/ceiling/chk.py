# Written with Claude (an AI model), 6 December 2026 (UTC), research round r29 (source `r29/ceiling/chk.py`); copied into the repository by
# INT31 for release 0.9.1; its argument <r27dir> is now the programs folder ../../programs (it was <r27>, whose item2/ held
# the programs). Not checked by a person.
"""r29 scratch (AI-written): Sel basis, c membership, pairings and ellrank gens for given ratios. Usage: python3 -I chk.py <repo> <r27dir> m:n ..."""
import sys, os, random
repo, r27 = sys.argv[1], sys.argv[2]
sys.path.insert(0, repo + '/scripts/census/g1_full'); sys.path.insert(0, r27)
import compare as CMP; RS = CMP.RS
from cassels_own import sqf, pairing
import cypari2; pari = cypari2.Pari()
from fractions import Fraction as Fr
for mn in sys.argv[3:]:
    m, n = map(int, mn.split(':'))
    b = m*m + n*n; es = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]
    sel = RS.full_selmer2(es, random.Random(1))[2]
    span = {(1, 1)}
    for t in sel: span |= {(sqf(u[0]*t[0]), sqf(u[1]*t[1])) for u in span}
    c = (1, sqf(2*b)); print(m, n, 'sel', sel, 'c', c, 'c in Sel', c in span, 'pairings', [pairing(m, n, s, seed=1) for s in sel])
    s1 = sum(es); s2 = es[0]*es[1] + es[0]*es[2] + es[1]*es[2]; s3 = es[0]*es[1]*es[2]
    E = pari.ellinit([0, -s1, 0, s2, -s3]); R = pari.ellrank(E)
    for P in R[3]:
        x = Fr(str(P[0])); q1 = x - es[0]; q2 = x - es[1]
        print('  ellrank', R[0], R[1], 'gen class', (sqf(q1.numerator*q1.denominator), sqf(q2.numerator*q2.denominator)))
