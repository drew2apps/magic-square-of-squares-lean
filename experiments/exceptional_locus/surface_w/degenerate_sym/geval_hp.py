# Written with Claude (an AI model). Tier D. High-precision version of geval.py (all arithmetic in PARI, 60 digits).
import cypari2, math
pari = cypari2.Pari()
pari.set_real_precision(60)
E = pari.ellinit([0, 0, 0, 4, 0])
OM = pari('ellinit([0,0,0,4,0]).omega')
ETA = pari.elleta(E)
I = pari('I')
M2 = pari.matrix(2, 2, [pari.real(OM[0]), pari.real(OM[1]), pari.imag(OM[0]), pari.imag(OM[1])])
M2i = M2**-1


def lam(z):
    ab = M2i*pari.matrix(2, 1, [pari.real(z), pari.imag(z)])
    a, b = ab[0, 0], ab[1, 0]
    a = a - pari.round(a); b = b - pari.round(b)
    z = a*OM[0] + b*OM[1]
    eta = a*ETA[0] + b*ETA[1]
    sg = pari.ellsigma(E, z)
    return -2*pari.log(pari.abs(sg)) + pari.real(z*eta)


def zB(X, V):
    if X == 0:
        return pari(0) if pari.abs(V - 1) < 1e-30 else pari.ellpointtoz(E, [0, 0])
    x = 2*(1 + V)/X**2; y = 4*(1 + V)/X**3
    return pari.ellpointtoz(E, [x, y])


TAUS = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))


class Rho:
    def __init__(self, rho):
        self.rho = rho = pari(rho)
        self.sr = pari.sqrt(rho)
        self.zO = zB(self.sr, pari.sqrt(1 - rho**2))
        self.M = rho; self.ab = 1 - rho**2; self.ch = 1 + rho**2

    def fs(self, t, c, sh1=1, sh2=1):
        r = self.rho; t = pari(t); c = pari(c)
        v1 = sh1*pari.sqrt(1 - r**2*t**4); v2 = sh2*pari.sqrt(1 - r**2/t**4)
        z1 = {1: zB(self.sr*t, v1), -1: zB(self.sr*t, -v1)}
        z2 = {1: zB(self.sr/t, v2), -1: zB(self.sr/t, -v2)}
        L = [lam(z1[e1] + c*z2[e2] - (1 + c)*self.zO) for e1, e2, ch in TAUS]
        w = v1*v2*t**2
        P = (self.ch**2*t**2 - 2*self.M**2*(1 + t**4))/self.ab if c == 1 else self.ab*t**2
        lp = pari.log(max(pari(1), pari.abs(t)))
        f = L[0] + L[3] + pari.log(pari.abs(w - P)) - 4*lp
        fi = L[1] + L[2] + pari.log(pari.abs(-w - P)) - 4*lp
        s = L[0] + L[1] + L[2] + L[3] + pari.log(pari.abs(w - P)) + pari.log(pari.abs(w + P)) - 8*lp
        return float(f), float(fi), float(s)
