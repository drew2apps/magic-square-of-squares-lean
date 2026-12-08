# Written with Claude (an AI model). Tier D. Rank-2 validation of the prefilter: E_2730 (tau = 20+7i, class 1, rank 2),
# exact Q = b1 P1 + b2 P2 + T over Q(i), target |X0(Q)|; the rank-2 box enumeration (K = 15) must flag Q.
import sys, numpy as np
sys.path.insert(0, '.')
from wp import p1
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9); pari.set_real_precision(60)
n0 = 2730; K = 15
E = pari.ellinit([0, 0, 0, -n0*n0, 0]); R = pari.ellrank(E, 1); G = pari.ellsaturation(E, R[3], 200)
print('rank', R[0], R[1], 'gens', G)
pari('nfK = nfinit(t^2+1)'); pari('iP(P) = [-P[1], t*P[2]]'); pari('EK = ellinit([0,0,0,-%d,0], nfK)' % (n0*n0)); pari('GG = %s' % str(G))
om = float(E.omega()[0])
def zu(P):
    z = pari.ellpointtoz(E, P); return complex(float(pari.real(z)), float(pari.imag(z)))/om
u1, u2 = zu(G[0]), zu(G[1])
uT = [0j] + [zu(pari(T)) for T in ['[0,0]', '[%d,0]' % n0, '[%d,0]' % (-n0)]]
ax = np.arange(-K, K+1); B = (ax[:, None] + 1j*ax[None, :]).ravel()
lat = (B[:, None]*u1 + B[None, :]*u2).ravel()
for (b1, b2, ti) in [((13, -7), (-11, 14), 2), ((15, 15), (-15, 2), 0)]:
    T = ['[0]', '[0,0]', '[%d,0]' % n0, '[%d,0]' % (-n0)][ti]
    pari('Q = elladd(EK, elladd(EK, elladd(EK, ellmul(EK, GG[1], %d), ellmul(EK, iP(GG[1]), %d)), elladd(EK, ellmul(EK, GG[2], %d), ellmul(EK, iP(GG[2]), %d))), %s)' % (b1[0], b1[1], b2[0], b2[1], T))
    absX = float(pari('abs(subst(lift(Q[1]), t, I))')); dig = len(str(pari('lift(Q[1])')))
    found = []
    for tj, ut in enumerate(uT):
        with np.errstate(all='ignore'): rel = np.nan_to_num(np.abs(np.abs(n0*p1(lat + ut))/absX - 1), nan=1.0)
        for i in np.nonzero(rel < 1e-9)[0]:
            found.append((complex(B[i // B.size]), complex(B[i % B.size]), tj, float(rel[i])))
    print('target', b1, b2, ti, 'X0 chars', dig, 'flagged', len(found), [f for f in found if f[0] == complex(*b1) and f[1] == complex(*b2)], flush=True)
