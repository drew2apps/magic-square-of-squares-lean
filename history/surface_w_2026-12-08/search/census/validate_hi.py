# Written with Claude (an AI model). Tier D. Validation of the numerical circle prefilter at high lattice height:
# take E_21 (tau = 2+i, degenerate class 7, rank 1, P = (-3, 36)), compute the point Q = beta P + T EXACTLY over Q(i)
# for a large beta, take target = |X0(Q)| (high-precision), and check that the numpy prefilter flags exactly this beta
# (and its symmetric images) among all |Re|, |Im| <= K.
import sys, numpy as np
sys.path.insert(0, '.')
from wp import p1
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9); pari.set_real_precision(80)
n0 = 21; K = 300
pari('nfK = nfinit(t^2+1)'); pari('iP(P) = [-P[1], t*P[2]]'); pari('EK = ellinit([0,0,0,-441,0], nfK)'); pari('P = [-3, 36]')
for (a, b, ti) in [(250, 173, 1), (-299, 7, 2), (123, -288, 3)]:
    T = ['[0]', '[0,0]', '[21,0]', '[-21,0]'][ti]
    Q = pari('Q = elladd(EK, elladd(EK, ellmul(EK, P, %d), ellmul(EK, iP(P), %d)), %s)' % (a, b, T))
    X0 = pari('X0 = lift(Q[1])')
    digits = len(str(X0))
    absX = float(pari('sqrt(abs(subst(X0, t, I))^2)'))
    E = pari.ellinit([0, 0, 0, -441, 0]); om = float(E.omega()[0])
    z = pari.ellpointtoz(E, [-3, 36]); u1 = complex(float(pari.real(z)), float(pari.imag(z)))/om
    uT = [0j] + [complex(float(pari.real(pari.ellpointtoz(E, pari(T2)))), float(pari.imag(pari.ellpointtoz(E, pari(T2)))))/om for T2 in ['[0,0]', '[21,0]', '[-21,0]']]
    ax = np.arange(-K, K+1); B = (ax[:, None] + 1j*ax[None, :]).ravel()
    found = []
    for tj, ut in enumerate(uT):
        with np.errstate(all='ignore'):
            rel = np.abs(np.abs(n0*p1(B*u1 + ut))/absX - 1)
        rel = np.nan_to_num(rel, nan=1.0)
        for i in np.nonzero(rel < 1e-9)[0]: found.append((int(B[i].real), int(B[i].imag), tj, float(rel[i])))
    print('beta', (a, b), 'T', ti, 'X0 digits', digits, '|X0| = %.6e' % absX, 'flagged:', found, flush=True)
