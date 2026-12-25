# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D. Individual 2-adic signs of M4b^{+-} (Q-forms (A0, +-B0)):
# prediction (table-free argument): w2(M4b^+) = -1, w2(M4b^-) = +1 for every k = v2(rs) >= 1.
import sys, math, random, cypari2
sys.path.insert(0, '.')
from rp_curves import coeffs
pari = cypari2.Pari(); pari.allocatemem(10**9)
rng = random.Random(31); cnt = {}; bad = 0
for it in range(3000):
    k = rng.choice([1, 1, 1, 2, 3, 5, 9, 20, 40])
    u = rng.randrange(1, 10**6, 2); w = rng.randrange(1, 10**6, 2)
    R, S = (w, 2**k*u) if rng.random() < .5 else (2**k*u, w)
    if rng.random() < .3: S = -S
    if math.gcd(R, S) != 1: continue
    C = coeffs(R, S)
    ws = tuple(int(pari.ellrootno(pari.ellinit(C[('M4b', e)]), 2)) for e in (1, -1))
    cnt[ws] = cnt.get(ws, 0) + 1
print('(w2(M4b^+), w2(M4b^-)) counts:', cnt)
