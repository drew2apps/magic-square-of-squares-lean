# Written with Claude (an AI model). Tier D. Psi_c at generic algebraic points of Y: the 4 points of the fibre
# phi_c^{-1}(Q) = {(R1, R2): R1 + c R2 = Q} for Q in E(Q(i)). Solve for R1 = (X, Y) by elimination, build the
# number field of each solution, compute Psi_1 and Psi_i there with PARI heights (absolute normalisation).
import sys, json, math
sys.path.insert(0, '.')
from hside import *

def run(r, s, Qlist, cfib):
    F = setup(r, s); S = F['S']; A = S[3]
    G = D_to_S(F, W, F['q']); iG = [-G[0], W*G[1]]; kap = D_to_S(F, P(1), -F['q'])
    rr, ss, tt = F['chg'][1], F['chg'][2], F['chg'][3]
    q, C, Dq = F['q'], F['C'], F['Dq']
    X = P('x'); Yv = P('yy')
    def xD_sym(px, py):
        XW = px + rr; YW = py + ss*px + tt
        return (YW + 2*q*(XW + C) - Dq**2/(2*q), YW)
    results = []
    for (qa_, qb_) in Qlist:
        Q = P.elladd(S, P.ellmul(S, G, qa_), P.ellmul(S, iG, qb_))
        if len(Q) == 1: continue
        XQ, YQ = Q[0], Q[1]
        lam = (YQ + Yv)/(XQ - X)
        x3 = lam**2 - XQ - X; y3 = lam*(XQ - x3) - YQ
        if cfib == 'i': x3, y3 = -x3, -W*y3      # c^{-1} = -i: (x,y) -> (-x, -i y)
        n1, d1 = xD_sym(X, Yv); n2, d2 = xD_sym(x3, y3)
        expr = n1*n2 - d1*d2
        num = P.numerator(P.lift(expr) if False else expr)
        # reduce modulo yy^2 = x^3 + A x
        red = P.lift(P.Mod(P.lift(num), P.lift(Yv**2 - (X**3 + A*X))) ) if False else None
        numl = P.lift(num)
        numl = P.subst(numl, 'yy', P('yy'))
        rem = P.polresultant(P.lift(numl), P.lift(Yv**2 - X**3 - A*X), 'yy') if False else None
        # write num = N0 + yy N1 after reducing powers of yy
        f = P.lift(numl)
        N = P.Mod(f, P('yy^2') - P.lift(X**3 + A*X))
        g = P.lift(N)
        N0 = P.polcoef(g, 0, 'yy'); N1 = P.polcoef(g, 1, 'yy')
        resx = N0**2 - (X**3 + A*X)*N1**2
        resx = P.numerator(resx)
        fac = P.nffactor(nf, P.lift(resx))
        print('Q', (qa_, qb_), 'c', cfib, 'factor degrees', [int(P.poldegree(fac[0][k], 'x')) for k in range(len(fac[0]))], 'mult', [int(z) for z in fac[1]], flush=True)
        for k in range(len(fac[0])):
            fpol = fac[0][k]
            dgr = int(P.poldegree(fpol, 'x'))
            if dgr > 4: continue
            # absolute field L = K[x]/fpol
            rq = P.rnfequation(nf, P.lift(fpol), 1)
            polL = rq[0]; aw = P.Mod(rq[1], polL); kk = int(rq[2])
            xroot = P.Mod(P('y'), polL) - kk*aw
            if int(P.poldegree(polL)) > 8: continue
            try:
                nfL = P.nfinit(polL)
            except Exception:
                continue
            def emb(z):
                z = P.lift(P(z))
                if str(P.type(z)) == 't_POL' and P.variable(z) == P('w'):
                    return P.Mod(P.subst(z, 'w', P.lift(aw)), polL)
                return P.Mod(z, polL)
            # evaluate N0, N1 at the root
            def ev(pol):
                pol = P.lift(pol)
                # pol is a polynomial in x with coefficients in Q[w]
                out = P.Mod(0, polL)
                for e in range(int(P.poldegree(pol, 'x')) + 1):
                    out += emb(P.polcoef(pol, e, 'x'))*xroot**e
                return out
            n1v = ev(N1)
            if n1v == 0: continue
            Yr = -ev(N0)/n1v
            EL = P.ellinit([0, 0, 0, emb(A), 0], nfL)
            R1 = [xroot, Yr]
            if not P.ellisoncurve(EL, R1): continue
            QL = [emb(Q[0]), emb(Q[1])]; kL = [emb(kap[0]), emb(kap[1])]; GL = [emb(G[0]), emb(G[1])]
            iL = emb(W)
            T = P.elladd(EL, QL, P.ellneg(EL, R1))
            R2 = T if cfib == '1' else ([-T[0], -iL*T[1]] if len(T) > 1 else T)
            hh = lambda Pt: 0.0 if len(Pt) == 1 else float(P.ellheight(EL, Pt))/int(P.poldegree(polL))
            def pair(A_, B_): return (hh(P.elladd(EL, A_, B_)) - hh(A_) - hh(B_))/2.0
            def cm(R, c): return R if (c == '1' or len(R) == 1) else [-R[0], iL*R[1]]
            hG = hh(GL)
            row = dict(Q=[qa_, qb_], cfib=cfib, deg_L=int(P.poldegree(polL)), hR1=hh(R1)/hG)
            for c in ('1', 'i'):
                val = pair(R1, cm(R2, c)) - pair(R1, cm(kL, c))/2 - pair(kL, cm(R2, c))/2 + pair(kL, cm(kL, c))/4
                row['Psi_' + c + '/hG'] = round(val/hG, 6)
            results.append(row); print(json.dumps(row), flush=True)
    return results

if __name__ == '__main__':
    r, s = int(sys.argv[1]), int(sys.argv[2])
    Ql = [(1, 0), (0, 1), (1, 1), (2, 0), (2, 1), (3, 0), (2, 2), (3, 1)]
    res = run(r, s, Ql, '1') + run(r, s, Ql[:4], 'i')
    json.dump(res, open('psi_fibre_%d_%d.json' % (r, s), 'w'), indent=1)
