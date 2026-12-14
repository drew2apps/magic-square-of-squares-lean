# Written with Claude (an AI model). Tier D. For a Q(i)-point P of D (e0-model), compare R2 = iota(conj P) with
# conj(R1), R1 = iota(P): find unit eps and k in {0, 1, -1} with R2 = [eps] conj(R1) + k kappa + torsion.
import sys; sys.path.insert(0, '.')
from r2core import *
def S_from_xv(B, x, v):
    u = x - 1; q = B['q']; C, D = B['C'], B['D']
    Xw = (2*q*(v+q) + D*u)/u**2
    Yw = (4*q**2*(v+q) + 2*q*(D*u + C*u**2) - P(D)**2*u**2/(2*q))/u**3
    return nfify(P.ellchangepoint([Xw, Yw], B['chg']))
def xv_from_S(B, R):
    RW = P.ellchangepointinv(R, B['chg']); X, Y = RW[0], RW[1]
    q, C, D = B['q'], B['C'], B['D']
    u = (2*q*(X + C) - P(D)**2/(2*q))/Y
    v = (X*u**2 - D*u)/(2*q) - q
    return 1 + u, v
cj = lambda c: P.subst(P.lift(P(c)), 'w', P('-w'))*P('Mod(1, w^2+1)')
for (r, s) in [(3, 2), (2, 1), (5, 2), (4, 1)]:
    B = build(r, s); S = B['S']
    G = nfify(S_from_D(B, W, 1)); kap = nfify(S_from_D(B, P(1), -1))
    # a non-degenerate Q(i)-point of S: 3G + [i]G*2 (rank-1 or rank-2 alike)
    for R1 in [nfify(gmul(S, G, 3, 2)), nfify(gmul(S, G, -2, 5))]:
        x, v = xv_from_S(B, R1)
        assert v**2 == B['e0']*B['s1']**2 - B['e0']*B['s2']**2*x**4
        assert S_from_xv(B, x, v) == R1
        R2 = S_from_xv(B, cj(x), cj(v))
        cR1 = conjpt(R1)
        found = []
        for eps in [(1,0),(0,1),(-1,0),(0,-1)]:
            for k in [0, 1, -1]:
                Z = add(S, gmul(S, cR1, *eps), mul(S, kap, k))
                if P.ellorder(S, add(S, R2, neg(S, Z))) > 0: found.append((eps, k))
        print((r, s), 'ab', B['ab'], 'R2 = [eps] conj(R1) + k kappa + T for (eps, k) in', found)
