# Written with Claude (an AI model). Tier D. Numerical checks of the ingredients of Lemmas T, SR (c0sym).
import sys, math, cmath, random
sys.path.insert(0, '.')
import geval_hp as G
from geval_hp import pari, E, lam, zB
import smallrho as S
random.seed(5)
OM = G.OM; om0 = complex(pari('ellinit([0,0,0,4,0]).omega[2]'))   # varpi(1-i)/2, a Z[i]-generator
q = math.exp(-math.pi)
# (a) theta formula: lam(z) = -2 log(|om0|/pi) + 2 pi (Im u)^2 - 2 log|sin pi u| - 2 sum log|P_n(u)|, u = z/om0
def lam_theta(z):
    u = z/om0
    v = -2*math.log(abs(om0)/math.pi) + 2*math.pi*u.imag**2 - 2*math.log(abs(cmath.sin(math.pi*u)))
    for n in range(1, 8):
        P = (1 - q**(2*n)*cmath.exp(2j*math.pi*u))*(1 - q**(2*n)*cmath.exp(-2j*math.pi*u))/(1 - q**(2*n))**2
        v -= 2*math.log(abs(P))
    return v
wa = 0
for k in range(30):
    z = complex(random.uniform(-2, 2), random.uniform(-2, 2))
    wa = max(wa, abs(lam_theta(z) - float(lam(pari(z)))))
print('(a) theta formula vs PARI lambda, max diff:', wa)
# (b) wp formula
def wp_csc(z):
    u = z/om0
    v = -1/3 + 1/cmath.sin(math.pi*u)**2
    for m in range(1, 8):
        for mm in (m, -m):
            v += 1/cmath.sin(math.pi*(u + mm*1j))**2 - 1/cmath.sin(math.pi*mm*1j)**2
    return (math.pi/om0)**2*v
wb = 0
for k in range(30):
    z = complex(random.uniform(-0.6, 0.6), random.uniform(-0.6, 0.6))
    wb = max(wb, abs(wp_csc(z) - complex(pari.ellwp(E, pari(z))))/abs(complex(pari.ellwp(E, pari(z)))))
print('(b) csc^2 formula for wp vs PARI, max rel diff:', wb)
# (c) circle checks
def Aser(X, K=30):
    s = 0; c = 1.0
    for k in range(K):
        s += c*X**(4*k + 1)/(4*k + 1); c *= (2*k + 1)/(2*k + 2)
    return s
for rho in (1e-3, 0.03, 0.06, 0.1):
    R = G.Rho(rho); b = S.bounds(rho)
    for c, cn in ((1, '1'), (1j, 'i')):
        mfA = mfB = -1e9; wz = 0; wN = 0; wprod = 1e9
        for k in range(240):
            th = 2*math.pi*(k + 0.5)/240; t = cmath.exp(1j*th)
            fA, fB, s = R.fs(t, c, 1, 1)
            mfA = max(mfA, fA); mfB = max(mfB, fB)
            X = math.sqrt(rho)*t
            z1s = -0.5*(Aser(X) + c*Aser(X.conjugate()) - (1 + c)*Aser(math.sqrt(rho)))
            v1 = complex(pari.sqrt(pari(1 - rho**2*t**4))); v2 = v1.conjugate()
            z1p = complex(zB(pari(X), pari(v1))) + c*complex(zB(pari(X.conjugate()), pari(v2))) - (1 + c)*complex(R.zO)
            d = z1p - z1s
            mm = G.M2i*pari.matrix(2, 1, [d.real, d.imag]); a_, b_ = mm[0, 0], mm[1, 0]
            dd = d - (round(float(a_))*complex(OM[0]) + round(float(b_))*complex(OM[1]))
            wz = max(wz, abs(dd))
            D = abs(1 - rho**2*t**4)
            if c == 1j:
                NA = 4*rho**2*math.sin(2*th)**2/(D + 1 - rho**2)
                Pc = (1 - rho**2)*t*t
            else:
                aa = (1 + rho**2)**2 - 4*rho**2*math.cos(2*th)
                NA = 16*rho**2*(1 + rho**2)**2*math.sin(th)**4/((1 - rho**2)*(aa + D*(1 - rho**2)))
                Pc = ((1 + rho**2)**2*t*t - 2*rho**2*(1 + t**4))/(1 - rho**2)
            wN = max(wN, abs(abs(v1*v2*t*t - Pc) - NA)/max(NA, 1e-300))
        f0, fi0, s0 = R.fs(1e-8, c, 1, 1)
        print('(c) rho=%g c=%s: max f_A=%.4f <= %.4f ; max f_B=%.4f <= %.4f ; sigma(0)=%.4f >= %.4f ; |z1 PARI - series| <= %.1e ; |N^A| formula rel err %.1e'
              % (rho, cn, mfA, b[cn]['fA'], mfB, b[cn]['fB'], s0, b[cn]['sigma0_lb'], wz, wN))
# (d) lambda_min and K_W
lmin = 1e9
for i in range(41):
    for j in range(41):
        z = (i/40 - 0.5)*complex(OM[0]) + (j/40 - 0.5)*complex(OM[1])
        if abs(z) < 1e-9: continue
        lmin = min(lmin, float(lam(pari(z))))
print('(d) grid min lambda = %.6f (log 2 = %.6f); elementary lower bound %.6f; K_W upper bound %.6f' % (lmin, math.log(2), b['lam_min_lb'], b['KW_ub']))
