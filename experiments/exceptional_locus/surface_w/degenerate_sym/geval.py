# Written with Claude (an AI model). Tier D. c0sym: own evaluator of g_oo^(c) on the fixed lemniscatic curve.
# D_rho: v^2 = 1 - rho^2 t^4 (s1 = 1, s2 = rho, e0 = 1); X = sqrt(rho) t, V = v puts every D_rho on C: V^2 = 1 - X^4.
# C -> W: y^2 = x^3 + 4x, x = 2(1+V)/X^2, y = 4(1+V)/X^3 (origin B = (0,1)); dx/(2y) = -(1/2) dX/V (sympy-checked).
# lambda(z) = -2 log|sigma(z)| + Re(z eta(z))  (Neron function for 2(O), PARI normalisation, up to a constant).
# g^(c)(y) = sum_tau chi(tau) lam(z_tau) + log|F_c|,  z_tau = z(P1^tau) + c z(P2^tau) - (1+c) z(O_rho).
import cypari2, cmath, math
pari = cypari2.Pari()
pari.set_real_precision(38)
E = pari.ellinit([0, 0, 0, 4, 0])
OM = [complex(w) for w in pari('ellinit([0,0,0,4,0]).omega')]
ETA = [complex(w) for w in pari.elleta(E)]
# real coordinates w.r.t. (om1, om2)
_det = (OM[0].conjugate()*OM[1]).imag


def coords(z):
    # z = a om1 + b om2, a, b real
    b = (OM[0].conjugate()*z).imag/_det
    a = (z*OM[1].conjugate()).imag/(-_det)
    return a, b


def reduce(z):
    a, b = coords(z)
    a -= round(a); b -= round(b)
    return a*OM[0] + b*OM[1]


def lam(z):
    z = reduce(z)
    if abs(z) < 1e-300:
        return float('inf')
    a, b = coords(z)
    eta = a*ETA[0] + b*ETA[1]
    sg = complex(pari.ellsigma(E, pari(z)))
    return -2*math.log(abs(sg)) + (z*eta).real


def zB(X, V):
    """elliptic log (origin B = (0,1)) of the point (X, V) of C; X may be huge."""
    if X == 0:
        return 0j if abs(V - 1) < 1e-12 else complex(pari.ellpointtoz(E, [0, 0]))
    x = 2*(1 + V)/X**2
    y = 4*(1 + V)/X**3
    if abs(1 + V) < 1e-12*max(1, abs(X)**2) and abs(X) > 1e6:
        pass
    return complex(pari.ellpointtoz(E, [pari(x), pari(y)]))


TAUS = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))   # (e1, e2, chi): tau = 1, tau1 (v2 -> -v2), tau2, tau3


class Rho:
    def __init__(self, rho):
        self.rho = rho
        self.sr = math.sqrt(rho)
        self.zO = zB(self.sr, cmath.sqrt(1 - rho*rho))
        self.M = rho; self.ab = 1 - rho*rho; self.ch = 1 + rho*rho

    def pts(self, t, sh1=1, sh2=1):
        r = self.rho
        v1 = sh1*cmath.sqrt(1 - r*r*t**4)
        v2 = sh2*cmath.sqrt(1 - r*r/t**4)
        return v1, v2

    def zs(self, t, v1, v2, c):
        z1p = zB(self.sr*t, v1); z1m = zB(self.sr*t, -v1)
        z2p = zB(self.sr/t, v2); z2m = zB(self.sr/t, -v2)
        z1 = {1: z1p, -1: z1m}; z2 = {1: z2p, -1: z2m}
        out = []
        for e1, e2, ch in TAUS:
            out.append((z1[e1] + c*z2[e2] - (1 + c)*self.zO, ch))
        return out

    def Pc(self, t, c):
        if c == 1:
            return (self.ch**2*t*t - 2*self.M**2*(1 + t**4))/self.ab
        return self.ab*t*t

    def g(self, t, c, sh1=1, sh2=1):
        v1, v2 = self.pts(t, sh1, sh2)
        w = v1*v2*t*t
        P = self.Pc(t, c)
        val = math.log(abs(w - P)) - math.log(abs(w + P))
        for z, ch in self.zs(t, v1, v2, c):
            val += ch*lam(z)
        return val

    def fs(self, t, c, sh1=1, sh2=1):
        """f = lam(z_1) + lam(z_tau3) + log|N_c| - 4 log+|t|,  s = sum lam + log|E_c| - 8 log+|t|."""
        v1, v2 = self.pts(t, sh1, sh2)
        w = v1*v2*t*t
        P = self.Pc(t, c)
        L = [lam(z) for z, ch in self.zs(t, v1, v2, c)]
        lp = math.log(max(1.0, abs(t)))
        f = L[0] + L[3] + math.log(abs(w - P)) - 4*lp
        fi = L[1] + L[2] + math.log(abs(-w - P)) - 4*lp
        s = sum(L) + math.log(abs(w - P)) + math.log(abs(w + P)) - 8*lp
        return f, fi, s


if __name__ == '__main__':
    R = Rho(0.75)
    for t in (1e-6, 0.3 + 0.2j, 1.0001, 0.99j + 0.001, 2.0, 1e5):
        print(t, R.g(t, 1), R.g(t, 1j), R.g(t, 1, -1, 1), R.g(t, 1j, 1, -1))
    print('2log7 =', 2*math.log(7))
