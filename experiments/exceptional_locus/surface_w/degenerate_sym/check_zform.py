# Written with Claude (an AI model). Tier D. Check of the closed forms of the four z_tau on |t| = r (Lemma G / LR) against PARI.
import sys, math, cmath
sys.path.insert(0, '.')
import geval_hp as G
from geval_hp import pari, zB
VP = 2.62205755429211981046
om = [complex(w) for w in G.OM]
def red(z):
    mm = G.M2i*pari.matrix(2, 1, [z.real, z.imag]); a = float(mm[0, 0]); b = float(mm[1, 0])
    return z - (round(a)*om[0] + round(b)*om[1])
def A(X, K=400):
    s = 0; c = 1.0
    for k in range(K):
        s += c*X**(4*k + 1)/(4*k + 1); c *= (2*k + 1)/(2*k + 2)
    return s
t0 = VP/2; tp = VP*(1 - 1j)/4; tm = -VP*(1 + 1j)/4
worst = 0
for rho in (0.2, 0.5, 0.8, 0.95):
    R = G.Rho(rho)
    for r in (0.1, 0.25):
        for th in (0.4, 2.0, 3.7, 5.5):
            t = r*cmath.exp(1j*th)
            sr = math.sqrt(rho)
            v1 = complex(pari.sqrt(pari(1 - rho**2*t**4)))     # principal (|X1| < 1)
            Y = t/sr; prY = cmath.sqrt(1 - Y**4)
            V2 = prY*rho/(-1j*t*t)                              # so that P2* = (Y, -i V2 t^2/rho) is principal
            al, be = A(sr*t), A(Y); da = VP/2 - A(sr)
            for c in (1, 1j):
                act = {}
                for e1 in (1, -1):
                    for e2 in (1, -1):
                        z1 = complex(zB(pari(sr*t), pari(e1*v1))); z2 = complex(zB(pari(sr/t), pari(e2*V2)))
                        act[(e1, e2)] = z1 + c*z2 - (1 + c)*complex(R.zO)
                if c == 1j:
                    Cpp = -(1 + 1j)*da/2
                    pred = {(1, 1): (be - al)/2 + Cpp, (-1, -1): (al - be)/2 + Cpp, (1, -1): t0 - (al + be)/2 + Cpp, (-1, 1): t0 + (al + be)/2 + Cpp}
                else:
                    pred = {(1, 1): tm - da - (al + 1j*be)/2, (-1, -1): tm - da + (al + 1j*be)/2, (1, -1): tp - da + (1j*be - al)/2, (-1, 1): tp - da + (al - 1j*be)/2}
                for k in pred:
                    worst = max(worst, abs(red(act[k] - pred[k])))
print('max |z_tau(PARI) - closed form| mod Lambda over 4 rho x 2 r x 4 theta x 2 c x 4 sheets:', worst)
