# Written with Claude (an AI model), reviewer rev_c4k. Numerical test of Chan (2.1) and (2.9) as read from the arXiv PDF
# (E_D: y^2 = x^3 - D^2 x, D squarefree; P = (r/s, y), x >= D: -log gcd(r,D) - 2log2 <= hhat - h <= -log gcd(r,D) + (2/3)log2;
#  hhat(P) >= (1/4) log D - (1/2) log 2 for non-torsion P), PARI normalisation (= Chan's lim h(nP)/n^2, checked separately).
import random, math; import cypari2; pari = cypari2.Pari(); pari.allocatemem(10**9, silent=True)
from math import gcd, log
rng = random.Random(5); lo21 = hi21 = None; lo29 = None; cnt = 0
for D in [d for d in range(5, 400) if int(pari.issquarefree(d))]:
    E = pari.ellinit([0, 0, 0, -D*D, 0])
    rk = pari.ellrank(E, 0)
    pts = list(rk[3]) if len(rk) > 3 else []
    if not pts: continue
    gens = pts
    for P in gens:
        for n in range(1, 7):
            for T in ([0], [0, 0], [D, 0], [-D, 0]):
                Q = pari.elladd(E, pari.ellmul(E, P, n), T)
                if len(Q) == 1: continue
                x = Q[0]; r, s = int(pari.numerator(x)), int(pari.denominator(x))
                hh = float(pari.ellheight(E, Q)); h = log(max(abs(r), abs(s)))
                if lo29 is None or hh - (0.25*log(D) - 0.5*log(2)) < lo29: lo29 = hh - (0.25*log(D) - 0.5*log(2))
                if r/s >= D:
                    d = hh - h + log(gcd(r, D)); cnt += 1
                    lo21 = d if lo21 is None else min(lo21, d); hi21 = d if hi21 is None else max(hi21, d)
print('(2.1): points with x >= D:', cnt, 'range of hhat - h + log gcd(r,D):', lo21, hi21, ' allowed [', -2*log(2), ',', 2/3*log(2), ']')
print('(2.9): min hhat - ((1/4)log D - (1/2)log 2) =', lo29)
