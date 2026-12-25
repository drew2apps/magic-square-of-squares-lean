# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D. M4c/M4e 2-adic pairs for large k = v2(rs).
import sys, math, random, cypari2
sys.path.insert(0, '.')
from rp_curves import coeffs
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
def v2(x):
    x = abs(int(x)); k = 0
    while x % 2 == 0: x //= 2; k += 1
    return k
for R, S in [(-80760620747, 2592551528979324657991680), (2**255, 772934811876149)]:
    print('k =', v2(R*S))
rng = random.Random(6); stat = {}; ex = {}
for k in list(range(38, 80)) + [100, 150, 200, 255]:
    for it in range(12):
        u = rng.randrange(1, 10**6, 2); w = rng.randrange(1, 10**6, 2)
        R, S = (w, 2**k*u) if it % 2 else (2**k*u, w)
        if math.gcd(R, S) != 1: continue
        C = coeffs(R, S)
        pr = []
        for nm in ('M4a', 'M6', 'M4c', 'M4e', 'M4b'):
            pr.append(int(pari.ellrootno(pari.ellinit(C[(nm, 1)]), 2))*int(pari.ellrootno(pari.ellinit(C[(nm, -1)]), 2)))
        stat.setdefault(k, {}); stat[k][tuple(pr)] = stat[k].get(tuple(pr), 0) + 1
        ex.setdefault((k, tuple(pr)), (R, S))
for k in sorted(stat): print(k, stat[k])
import pickle; pickle.dump(ex, open('rp_m4c3_ex.pkl', 'wb'))
