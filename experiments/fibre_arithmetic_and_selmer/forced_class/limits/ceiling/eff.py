# Written with Claude (an AI model), 6 December 2026 (UTC), research round r29 (source `r29/ceiling/eff.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""r29 scratch (AI-written): ellrank at a given effort for one ratio. Usage: python3 -I eff.py m n EFFORT"""
import sys, time, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
m, n, eff = map(int, sys.argv[1:4])
b = m*m + n*n; es = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]
s1 = sum(es); s2 = es[0]*es[1] + es[0]*es[2] + es[1]*es[2]; s3 = es[0]*es[1]*es[2]
E = pari.ellinit([0, -s1, 0, s2, -s3]); t = time.time(); R = pari.ellrank(E, eff); print(m, n, eff, R, '%.1fs' % (time.time() - t))
