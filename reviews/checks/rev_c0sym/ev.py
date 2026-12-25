# Written with Claude (an AI model). rev_c0sym: reviewer's own evaluator of g_oo^(c), independent of PARI and of c0sym.
# Curve C: V^2 = 1 - X^4, uniformised by the lemniscate sine: (X, V) = (sl u, sl' u), u = int_{(0,1)} dX/V.
# Lattice L = (1+i) varpi Z[i].  u(X, V0) = X R_F(1-X^2, 1+X^2, 1) with V0 = sqrt(1-X^2) sqrt(1+X^2) (principal roots);
# u(X, -V0) = varpi - u(X, V0).  lambda(u) = -2 log|theta1(pi v | tau)/(pi theta1'(0))| + 2 pi (Im v)^2/Im tau - 2 log|w1|,
# v = u/w1, (w1, w2) = ((1+i) varpi, (1-i) varpi)... normalised by lambda(u) + 2 log|u| -> 0.
from flint import acb, arb, ctx
import math, cmath
ctx.prec = 200
ONE = acb(1)
VARPI = 2*arb(1).elliptic_k() if False else None
# varpi = 2 int_0^1 dt/sqrt(1-t^4) = 2 R_F(0,1,2)?  use u0(1) = R_F(0, 2, 1):
VARPI = 2*acb.elliptic_rf(acb(0), acb(2), acb(1))
W1 = (1 + 1j)*VARPI
W2 = (1 - 1j)*VARPI       # basis of L (W1, W2 = -i W1)
TAU = W2/W1               # = -i  -> need Im tau > 0: use (W1, W2') with W2' = i W1
W2 = 1j*W1
TAU = acb(0, 1)
def u0(X):
    X = acb(X)
    return X*acb.elliptic_rf(1 - X*X, 1 + X*X, ONE), (1 - X*X).sqrt()*(1 + X*X).sqrt()
def uP(X, V):
    """abelian integral of the point (X, V) (V must be +-V0 up to rounding)."""
    u, V0 = u0(X)
    if abs(complex(V - V0)) <= abs(complex(V + V0)):
        return u
    return VARPI - u
def reduce(u):
    v = u/W1                 # coordinates a + b i  wrt (W1, i W1) since TAU = i
    a = round(float(v.real.mid())); b = round(float(v.imag.mid()))
    return u - (a + 1j*b)*W1
_th1p = None
def lam(u):
    global _th1p
    u = reduce(acb(u))
    v = u/W1
    if _th1p is None:
        # theta1'(0) = 2 pi eta(tau)^3 in arb's convention theta1(z) = 2 q^(1/4) sum ... sin((2n+1) pi z)
        _th1p = 2*acb.pi()*TAU.modular_eta()**3
    th = acb.modular_theta(v, TAU)[0]
    return -2*(th/_th1p).abs_lower().log() if False else (-2*(abs(th/_th1p)).log() + 2*arb.pi()*v.imag*v.imag - 2*abs(W1).log())
class Rho:
    def __init__(self, rho):
        self.rho = acb(rho); r = self.rho
        self.sr = r.sqrt()
        self.uO = uP(self.sr, (1 - r*r).sqrt())
        self.M = r; self.ab = 1 - r*r; self.ch = 1 + r*r
    def sheets(self, t):
        r = self.rho; t = acb(t)
        X1 = self.sr*t; X2 = self.sr/t
        _, V1 = u0(X1); _, V2 = u0(X2)
        return X1, V1, X2, V2
    def Pc(self, t, c):
        t = acb(t)
        if c == 1:
            return (self.ch**2*t*t - 2*self.M**2*(1 + t**4))/self.ab
        return self.ab*t*t
    def terms(self, t, c, e1=1, e2=1):
        """returns dict with lam values on the 4 deck translates, w, P, for the H-point with sheet signs (e1, e2)
        relative to the principal branches V0."""
        t = acb(t)
        X1, V1, X2, V2 = self.sheets(t)
        V1 = e1*V1; V2 = e2*V2
        u1 = {1: uP(X1, V1), -1: uP(X1, -V1)}
        u2 = {1: uP(X2, V2), -1: uP(X2, -V2)}
        c = acb(c)
        L = {}
        for (a, b) in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            L[(a, b)] = lam(u1[a] + c*u2[b] - (1 + c)*self.uO)
        # w = y1 y2 t^2 in the scaled model (s1 = 1, e0 = 1): V's are the y's
        w = V1*V2*t*t
        return L, w
    def g(self, t, c, e1=1, e2=1):
        L, w = self.terms(t, c, e1, e2)
        P = self.Pc(t, 1 if c == 1 else 1j)
        return L[(1, 1)] - L[(1, -1)] - L[(-1, 1)] + L[(-1, -1)] + abs(w - P).log() - abs(w + P).log()
    def F(self, t, c, e1=1, e2=1):
        L, w = self.terms(t, c, e1, e2)
        P = self.Pc(t, 1 if c == 1 else 1j)
        return L[(1, 1)] + L[(-1, -1)] + abs(w - P).log()
    def sigma(self, t, c, e1=1, e2=1):
        L, w = self.terms(t, c, e1, e2)
        P = self.Pc(t, 1 if c == 1 else 1j)
        t = acb(t)
        return sum(L.values()) + abs(w - P).log() + abs(w + P).log() - 8*max(0.0, math.log(abs(complex(t))))
