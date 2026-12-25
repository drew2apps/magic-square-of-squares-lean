# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D.
# Individual PARI w2 of M4c^{+-}, M4e^{+-}, M4a^{+-}, M6^{+-}, M4b^{+-} versus the predictions (KD table / Tate):
# M4c: (-1,-1) for all k; M4e: c4' = -81 (ab)^2 Ue = 13 mod 16 -> (-1,-1); M4a: (+1,-1); M6: (-1,-1).
import sys, math, random, cypari2
sys.path.insert(0, '.')
from rp_curves import coeffs
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
rng = random.Random(10)
pred = {'M4c': (-1, -1), 'M4e': (-1, -1), 'M4a': (1, -1), 'M6': (-1, -1)}
wrong = {}
for k in range(1, 300):
    for it in range(3):
        u = rng.randrange(1, 10**3, 2); R = rng.randrange(1, 10**3, 2)
        R, S = (R, 2**k*u) if it % 2 == 0 else (2**k*u, R)
        if math.gcd(R, S) != 1: continue
        C = coeffs(R, S)
        for nm in pred:
            w = tuple(int(pari.ellrootno(pari.ellinit(C[(nm, e)]), 2)) for e in (1, -1))
            if w != pred[nm]: wrong.setdefault(nm, set()).add(k)
for nm in pred: print(nm, 'k with PARI != prediction:', sorted(wrong.get(nm, [])))
