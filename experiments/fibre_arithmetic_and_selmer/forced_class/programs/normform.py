# Written with Claude (an AI model), 5 December 2026 (UTC), research round r27 (source `r27/item2/normform.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""Item 2: the conic points of Cassels' formula from ONE norm equation V^2 - d U^2 = a.
AI-written (Claude), unreviewed.
With 2b = d k^2 (d squarefree), alpha = -2b m^2 a, gamma = 2b n^2 a:
  Q_s: u^2 - d um^2 = alpha w^2   has  (u, um, w) = (d k m U, k m V, 1)       if V^2 - d U^2 = a
  Q_m: u^2 - d us^2 = gamma w^2   has  (u, us, w) = (d k n U2, k n W2, 1)     with W2 + U2 sqrt(d) = (V + U sqrt d)(x0 + y0 sqrt d),
                                   x0 = (m+n)/(m-n), y0 = k/(m-n)  (norm -1, since (m+n)^2 + (m-n)^2 = 2b)
  Q_r: d um^2 - d us^2 = (gamma - alpha) w^2  has (um, us, w) = (k m^2, k n^2, 1)
So the pairing <(1,2b,2b), s> is a function of the ratio and of one solution of V^2 - d U^2 = a."""
import sys, math
from fractions import Fraction as Fr
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cassels_own as CO
def norm_points(m, n):
    b = m*m+n*n; a = m*m-n*n; d = CO.sqf(2*b); k2 = Fr(2*b, d); k = Fr(math.isqrt(int(k2))); assert k*k == k2
    if d == 1:                      # 2b a square: V = (a+1)/2, U = (a-1)/2
        V, U = Fr(a+1, 2), Fr(a-1, 2)
    else:
        M = CO.pari.matdiagonal([1, -d, -a]); s = CO.pari.qfsolve(M)
        if str(CO.pari.type(s)).strip('"') != 't_COL':
            return None             # V^2 - d U^2 = a insoluble (at the prime int(s)): class not in Sel^2
        V, U, W = [Fr(int(t)) for t in s]; V, U = V/W, U/W
    assert V*V - d*U*U == a
    x0 = Fr(m+n, m-n); y0 = k/(m-n); assert x0*x0 - d*y0*y0 == -1
    W2 = V*x0 + d*U*y0; U2 = V*y0 + U*x0; assert W2*W2 - d*U2*U2 == -a
    Ps = [d*k*m*U, k*m*V, Fr(1)]; Pm = [d*k*n*U2, k*n*W2, Fr(1)]; Pr = [k*m*m, k*n*n, Fr(1)]
    return (V, U), Ps, Pm, Pr
def install(S):
    """replace the conic points of a cassels_own.Setup by the norm-equation ones"""
    r = norm_points(S.m, S.n)
    if r is None: return None
    _, Ps, Pm, Pr = r
    def prim(P):                   # a primitive integer vector for the projective point
        L = 1
        for t in P: L = L * Fr(t).denominator // math.gcd(L, Fr(t).denominator)
        v = [int(Fr(t) * L) for t in P]; g = 0
        for t in v: g = math.gcd(g, t)
        return [Fr(t // g) for t in v]
    S.Ps, S.Pm, S.Pr = prim(Ps), prim(Pm), prim(Pr)
    al, ga, d = S.al, S.ga, S.d
    U_, M_, W_ = S.Ps
    assert U_*U_ - d*M_*M_ - al*W_*W_ == 0
    U_, S_, W_ = S.Pm; assert U_*U_ - d*S_*S_ - ga*W_*W_ == 0
    M_, S_, W_ = S.Pr; assert d*M_*M_ - d*S_*S_ - (ga-al)*W_*W_ == 0
    return S
