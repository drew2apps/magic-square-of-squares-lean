# Written with Claude (an AI model). Planted control for route H12 (a single condition, so the planted point lies on the
# twisted source curve y^2 = d C1 C2 Wt and both maps apply): search t0 of small height until the twist E_d has rank
# [1,1]; then the Demjanenko-Manin listing (bound, multiples, |a| = |a'| roots) must contain X1 = d c t0^2 and X2 = d c/t0^2.
import os, sys
from fractions import Fraction as Fr
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import dm_fibre as D
sys.path.insert(0, HERE)
import wdm2 as D2
from routes import route, ainv, five
P, X = D.P, D.X
def sqfree(n):
    F = P.factor(int(n)); d = -1 if n < 0 else 1
    for i in range(len(F[0])):
        if int(F[1][i]) % 2 and int(F[0][i]) > 0: d *= int(F[0][i])
    return d
FIB = [tuple(map(int, a.split(","))) for a in sys.argv[1:]] or [(5, 2), (13, 6)]
for (r, s) in FIB:
    rt = route('H12', r, s); hit = False
    for H in range(2, 9):
        for p in range(1, H + 1):
            q = H
            if gcd(p, q) != 1: continue
            for t0 in (Fr(p, q), Fr(q, p)):
                v = five(r, s, t0); d = sqfree(v[0] * v[1] * v[4])
                if d == 1: continue
                es = tuple(d * e for e in rt['es']); c = d * rt['c']; a2, a4, a6 = ainv(es)
                Ep = P.ellinit([0, a2, 0, a4, a6]); R = P.ellrank(Ep, 2)
                if not (int(R[0]) == 1 and int(R[1]) == 1): continue
                E = X.Ell(a2, a4, a6)
                g = [z for z in P.ellsaturation(Ep, R[3], 500) if P.ellorder(Ep, z) == 0][0]; G = (Fr(str(g[0])), Fr(str(g[1])))
                tors = D.torsion_from(E, [[str(z[0]), str(z[1])] for z in D2.tp(Ep)])
                lo, hi, B, U, k = D.EAD.enclose(E, G)
                K = B + U + 2 * D.SE.ln_bounds(abs(c))[1]; amax = int((K / lo + 1) / 2)
                cand = set(); Q = None
                for a in range(amax + 1):
                    for T in tors:
                        Z = E.add(Q, T)
                        if Z is not None: cand.add(Z[0])
                    Q = E.add(Q, G)
                cand |= D.same_abs_roots(E, Fr(c), tors)
                X1 = c * t0 * t0; X2 = c / (t0 * t0)
                print('planted H12 (%d,%d) twist d=%d at t0=%s: E_d rank 1, amax=%d, X1 found %s, X2 found %s'
                      % (r, s, d, t0, amax, X1 in cand, X2 in cand), flush=True)
                hit = True; break
            if hit: break
        if hit: break
    if not hit: print('planted H12 (%d,%d): no rank-1 twist found for t0 of height <= 8' % (r, s), flush=True)
