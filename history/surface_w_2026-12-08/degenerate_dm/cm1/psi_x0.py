# Written with Claude (an AI model). Tier D. Lower bound for C0 (R3c) from the informative points of Y over
# L = Q(i)(sqrt(e0)) lying over x = 0 (R1: V = 0) and x = oo: Galois acts as tau3 there, so Psi is not forced to 0.
# Psi_c(y) = <R1 - kappa/2, c (R2 - kappa/2)>, computed with PARI heights over L, divided by [L:Q] = 4.
import sys, json, math
sys.path.insert(0, '.')
from hside import *

def run(r, s):
    F = setup(r, s); S = F['S']; ab = F['ab']; s1, s2 = F['s1'], F['s2']
    G = D_to_S(F, W, F['q']); kap = D_to_S(F, P(1), -F['q'])
    e = abs(ab)  # sqrt(ab) generates the same field over Q(i) as sqrt(e0)
    rq = P.rnfequation(nf, P('y^2 - (%d)' % ab), 1)
    polL = rq[0]; aw = P.Mod(rq[1], polL); kk = int(rq[2])
    sq = P.Mod(P('y'), polL) - kk*aw          # sqrt(ab)
    nfL = P.nfinit(polL)
    def emb(z):
        z = P.lift(P(z))
        return P.Mod(P.subst(z, 'w', P.lift(aw)), polL) if str(P.type(z)) == 't_POL' else P.Mod(z, polL)
    iL = emb(W)
    EL = P.ellinit([0, 0, 0, emb(S[3]), 0], nfL)
    def E2(Pt): return Pt if len(Pt) == 1 else [emb(Pt[0]), emb(Pt[1])]
    # point of D_ab with U = 0 or V = 0 in weighted coords: D_ab: ab y^2 = s1^2 U^4 - s2^2 V^4.
    # affine x = V/U: x = 0 -> v = ab*y = +-sqrt(ab)*s1 ; we use D_to_S with x = 0, v = sqrt(ab)*s1*sg
    out = []
    hh = lambda Pt: 0.0 if len(Pt) == 1 else float(P.ellheight(EL, Pt))/4.0
    def pair(A, B): return (hh(P.elladd(EL, A, B)) - hh(A) - hh(B))/2.0
    def cm(R, c): return R if (c == '1' or len(R) == 1) else [-R[0], iL*R[1]]
    GL = E2(G); kL = E2(kap); hG = hh(GL)
    for sg1 in (1, -1):
        R1 = D_to_S(F, P.Mod(0, polL)*1 + 0, sg1*sq*s1)   # x = 0
        R1 = [P.Mod(P.lift(R1[0]), polL), P.Mod(P.lift(R1[1]), polL)]
        assert P.ellisoncurve(EL, R1)
        # x = oo point: use the symmetric chart: x(R2) = oo. Get it as the point with u = x - 1 -> oo, i.e.
        # the limit of Washington's map: X = lim (2q(v+q) + D u)/u^2 with v ~ +- sqrt(A4) u^2 ->
        # X = 2q sqrt(A4) + ... ; easier: R2 = kappa - R2' where R2' is the other point over x = oo; use the
        # identity sum of a fibre = kappa and the two poles: compute the x = oo points as limits numerically is
        # messy, so instead use the formula X_W = (2q (v + q) + D u)/u^2 with v = c u^2 + d u + ...: leading terms.
        for sg2 in (1, -1):
            # v^2 = A4 u^4 + 4A4 u^3 + ... ; sqrt(A4) = sqrt(-ab s2^2) = i s2 sqrt(ab)
            c2 = sg2*iL*s2*sq                       # v = c2 u^2 + c1 u + c0 + O(1/u)
            A4 = emb(F['A4']); q = emb(F['q']); C = emb(F['C']); Dq = emb(F['Dq'])
            c1 = 4*A4/(2*c2)                       # from 2 c2 c1 = 4A4
            c0 = (6*A4 - c1**2)/(2*c2)            # from c1^2 + 2 c2 c0 = 6A4
            XW = 2*q*c2                             # lim (2q(v+q) + D u)/u^2
            # Y_W = lim (4q^2(v+q) + 2q(D u + C u^2) - D^2 u^2/(2q))/u^3 = 4 q^2 c2 * lim u^2/u^3 ... -> need next order
            # Y_W = [4q^2 (c2 u^2 + c1 u + c0 + q) + 2q C u^2 + 2q D u - D^2 u^2/(2q)]/u^3 -> 0 * ... -> leading u^2/u^3 -> 0?
            # So the x = oo points are the points of E_W with Y_W finite: solve E_W for Y at X = XW (two roots).
            EWL = P.ellinit([emb(F['a1']), emb(F['a2']), emb(F['a3']), emb(F['EW'][3]), emb(F['EW'][4])], nfL)
            Yp = P('x')
            eqn = Yp**2 + emb(F['a1'])*XW*Yp + emb(F['a3'])*Yp - (XW**3 + emb(F['a2'])*XW**2 + emb(F['EW'][3])*XW + emb(F['EW'][4]))
            rts = P.nfroots(nfL, P.lift(eqn))
            for Yv in rts:
                RW = [XW, P.Mod(Yv, polL)]
                if not P.ellisoncurve(EWL, RW): continue
                R2 = P.ellchangepoint(RW, [emb(z) for z in F['chg']])
                if not P.ellisoncurve(EL, R2): continue
                row = dict(sg1=sg1, sg2=sg2)
                for c in ('1', 'i'):
                    val = pair(R1, cm(R2, c)) - pair(R1, cm(kL, c))/2 - pair(kL, cm(R2, c))/2 + pair(kL, cm(kL, c))/4
                    row['Psi_' + c + '/hG'] = val/hG
                out.append(row)
    return dict(tau=[r, s], hG=hG, rows=out)

if __name__ == '__main__':
    for (r, s) in [(2, 1), (4, 1), (5, 4), (8, 3)]:
        print(json.dumps(run(r, s)), flush=True)
