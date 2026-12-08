# Written with Claude (an AI model). Tier D. Frequency of rank E_m = 0 (m = s1 s2) over ALL primitive tau, r <= RMAX,
# compared with T' (r <= 300: 70 of 214).
import sys
from math import gcd
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
RMAX = int(sys.argv[1]); n = z = u = 0
for r in range(2, RMAX + 1):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        m = (r*r - s*s) * 2*r*s
        R = pari.ellrank(pari.ellminimalmodel(pari.ellinit([0, 0, 0, -m*m, 0])))
        n += 1; z += int(R[1]) == 0; u += int(R[0]) != int(R[1])
print(f'all tau, r <= {RMAX}: {n} fibres, rank E_m = 0 on {z} ({100*z/n:.1f}%), undecided {u}')
