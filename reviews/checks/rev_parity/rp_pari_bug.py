# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D.
# Isolate the PARI ellrootno(E, 2) anomaly on M4c at v2(rs) = 63, 255. Mathematical control: as s -> 0 2-adically
# (k = v2(s) -> infinity, r fixed), M4c^{+-}(r, s) -> L_r: y^2 = x^3 + 5184 r^16 x (B0 has the factor rs), a fixed
# nonsingular curve over Q_2 with the same v2(Delta) = 24, so w2(M4c^{+-}) is eventually constant in k and equal to w2(L_r).
import sys, math, random, cypari2
sys.path.insert(0, '.')
from rp_curves import coeffs
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
print(pari('version()'))
rng = random.Random(9)
for k in [62, 63, 64, 126, 127, 128, 191, 255, 256, 319, 383, 511]:
    res = []
    for it in range(4):
        u = rng.randrange(1, 10**3, 2); R = rng.randrange(1, 10**3, 2); S = 2**k*u
        C = coeffs(R, S)
        E = {e: pari.ellinit(C[('M4c', e)]) for e in (1, -1)}
        w = {e: int(pari.ellrootno(E[e], 2)) for e in (1, -1)}
        Em = {e: pari.ellminimalmodel(E[e]) for e in (1, -1)}
        wm = {e: int(pari.ellrootno(Em[e], 2)) for e in (1, -1)}
        Lr = pari.ellinit([0, 0, 0, 5184*R**16, 0]); wl = int(pari.ellrootno(Lr, 2))
        # perturb B by 2^(k+40) (same Q_2-class, different integer model)
        c = C[('M4c', 1)]; Ep = pari.ellinit([0, 0, 0, c[3], c[4] + 2**(k + 60)*3])
        wp = int(pari.ellrootno(Ep, 2))
        lr = pari.elllocalred(E[1], 2)
        res.append((w[1], w[-1], wm[1], wm[-1], wp, wl, int(lr[0]), int(lr[1])))
    print(k, res)
