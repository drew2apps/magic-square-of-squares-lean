# Written with Claude (an AI model). Tier D. Check the Weierstrass models of E'_S, E''_S by point counts at split p.
import sys, random
sys.path.insert(0, '.')
from qiq_lib import *
random.seed(5)
def legendre(v, p):
    v %= p
    return 0 if v == 0 else (1 if pow(v, (p-1)//2, p) == 1 else -1)
def redK(z, p, root):
    L = pari.lift(z); c0 = pari.polcoef(L, 0); c1 = pari.polcoef(L, 1)
    return int((c0 + c1*root) % p)
bad = tested = 0
for it in range(5):
    while True:
        r, s = random.randint(2, 40), random.randint(1, 39)
        if r > s and (r - s) % 2 and gcd(r, s) == 1: break
    c = random.choice([1, 7, 17, 23, 161])
    Z = forms_tau((r, s)); T = fibre_data(r, s)
    for S in [(1,2,3),(1,2,4),(1,3,4),(2,3,4)]:
        for dual in (False, True):
            ai = curve_S((r, s), S, c, dual)
            for p in [13, 17, 29, 37, 41, 53, 61]:
                if (T['m']*T['a']*T['b']*T['N']*c) % p == 0: continue
                root = int(pari.lift(pari.sqrt(pari.Mod(-1, p))))
                aip = [redK(pari.Mod(x, pari('y^2+1')) if not isinstance(x, int) else pari.Mod(x, pari('y^2+1')), p, root) for x in ai]
                try:
                    Ep = pari.ellinit(aip, p); nE = int(pari.ellcard(Ep))
                except Exception: continue
                uv = [(redK(Z[j][1], p, root), redK(Z[j][0], p, root)) if dual else (redK(Z[j][0], p, root), redK(Z[j][1], p, root)) for j in S]
                cnt = 1
                for X in range(p):
                    v = c
                    for (u, w) in uv: v = v * (u*X + w) % p
                    cnt += 1 + legendre(v, p)
                tested += 1
                if cnt != nE: bad += 1
print("E'_S / E''_S Weierstrass models vs direct counts:", tested, 'tests,', bad, 'mismatches')
