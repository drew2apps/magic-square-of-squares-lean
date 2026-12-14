# Written with Claude (an AI model). Tier D. Numerical test of R3c: for points y = (R1, R2) of Y over quadratic
# extensions L of Q(i) (R1 = alpha G + T in E(Q(i)), R2 one of the two points with x(R2) = 1/x(R1)), compute
#   rho_c(y) = <R1 - kappa/2, c (R2 - kappa/2)> / h(G)   (absolute heights)
# R3c predicts |rho_c(y)| <= C0(c)/h(G), bounded as alpha grows.
import sys, json, math
sys.path.insert(0, '.')
from hside import *
r, s = int(sys.argv[1]), int(sys.argv[2]); amax = int(sys.argv[3]) if len(sys.argv) > 3 else 3
F = setup(r, s); S = F['S']
G = D_to_S(F, W, F['q']); iG = [-G[0], W*G[1]]
kap = D_to_S(F, P(1), -F['q'])
Tl = [[0], [P(0), P(0)], [2*W*F['ab']*F['m'], P(0)], [-2*W*F['ab']*F['m'], P(0)]]
hGK = float(P.ellheight(S, G)) / 2.0
results = []
for a in range(-amax, amax+1):
    for b in range(-amax, amax+1):
        for ti in range(4):
            R1 = P.elladd(S, P.elladd(S, P.ellmul(S, G, a), P.ellmul(S, iG, b)), Tl[ti])
            if len(R1) == 1: continue
            x1, v1 = S_to_D(F, R1)
            x2 = 1/x1
            delta = F['ab']*(F['s1']**2 - F['s2']**2*x2**4)
            if P.nfissquare(nf, P.lift(delta)) if False else False: pass
            pol = P('y^2') - P.subst(P.lift(delta), 'w', P('w'))
            # absolute field L = K(sqrt(delta))
            dl = P.lift(delta); den = P.denominator(P.content(dl)) if str(P.type(dl)) == 't_POL' else P.denominator(dl)
            dint = dl*den**2
            try:
                rq = P.rnfequation(nf, P('y^2 - (%s)' % str(dint)), 1)
            except Exception as e:
                continue
            polL = rq[0]
            if P.poldegree(polL) != 4: continue
            aw = P.Mod(rq[1], polL); kk = int(rq[2])
            yroot = (P.Mod(P('y'), polL) - kk*aw)/den    # sqrt(delta) in L
            def emb(z):
                z = P.lift(P(z))
                return P.Mod(P.subst(z, 'w', P.lift(aw)), polL) if str(P.type(z)) == 't_POL' else P.Mod(z, polL)
            try:
                nfL = P.nfinit(polL)
            except Exception:
                continue
            EL = P.ellinit([0, 0, 0, emb(S[3]), 0], nfL)
            def E2(Pt): return Pt if len(Pt) == 1 else [emb(Pt[0]), emb(Pt[1])]
            # R2 over L: v2 = +- sqrt(delta); use D_to_S formulas with L-valued input
            x2L = emb(x2); v2L = yroot
            assert v2L**2 == emb(delta)
            # D_to_S needs rational constants: all of F's are rational in the ab-model
            R2 = D_to_S(F, x2L, v2L)
            R2 = [P.Mod(P.lift(R2[0]), polL), P.Mod(P.lift(R2[1]), polL)] if len(R2) > 1 else R2
            assert P.ellisoncurve(EL, R2)
            R1L = E2(R1); kL = E2(kap); GL = E2(G)
            iL = emb(W)
            def cm(R, c): return R if (c == '1' or len(R) == 1) else [-R[0], iL*R[1]]
            def hh(Pt): return 0.0 if len(Pt) == 1 else float(P.ellheight(EL, Pt)) / 4.0
            def pair(A, B): return (hh(P.elladd(EL, A, B)) - hh(A) - hh(B)) / 2.0
            hG = hh(GL)
            row = dict(a=a, b=b, T=ti, x1=str(x1)[:60], hR1=hh(R1L)/hG)
            for c in ('1', 'i'):
                val = pair(R1L, cm(R2, c)) - pair(R1L, cm(kL, c))/2 - pair(kL, cm(R2, c))/2 + pair(kL, cm(kL, c))/4
                row['rho_' + c] = val / hG
            row['hG_abs'] = hG; row['hGK_abs'] = hGK
            results.append(row)
            print(json.dumps(row), flush=True)
json.dump(results, open('r3c_test_%d_%d.json' % (r, s), 'w'), indent=1)
