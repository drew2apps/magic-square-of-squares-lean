# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D.
# Investigate the M4c 2-adic pair sign as a function of k = v2(rs).
import sys, math, random, cypari2
sys.path.insert(0, '.')
from rp_curves import coeffs
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
def v2(x):
    x = abs(int(x)); k = 0
    while x % 2 == 0: x //= 2; k += 1
    return k
rng = random.Random(5)
stat = {}
for it in range(3000):
    k = rng.randrange(1, 40)
    u = rng.randrange(1, 10**6, 2); w = rng.randrange(1, 10**6, 2)
    R, S = (w, 2**k*u) if rng.random() < .5 else (2**k*u, w)
    if math.gcd(R, S) != 1: continue
    C = coeffs(R, S)
    out = []
    for nm in ('M4c', 'M4e'):
        Ep, Em = pari.ellinit(C[(nm, 1)]), pari.ellinit(C[(nm, -1)])
        out.append(int(pari.ellrootno(Ep, 2))*int(pari.ellrootno(Em, 2)))
    key = (k, tuple(out)); stat[key] = stat.get(key, 0) + 1
for k in range(1, 40):
    row = {kk[1]: v for kk, v in stat.items() if kk[0] == k}
    print(k, row)
