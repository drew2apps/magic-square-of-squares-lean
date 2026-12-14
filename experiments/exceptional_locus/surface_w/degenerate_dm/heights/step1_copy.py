# Written with Claude (an AI model). Tier D.
# Step 1: D: e0 y^2 = s1^2 U^4 - s2^2 V^4 over Q(i) -> Weierstrass E_W (base point (1:1), u = V/U - 1),
# short model S: y^2 = x^3 + A x over Q(i), isomorphism E_n -> S (E_n: y^2 = x^3 - n^2 x over Q),
# images of the 8 degenerate points, generator / P_tri, torsion, (1+i)-saturation.
# Release 0.9.2 (R092): the models D -> E_W -> S and the images of the 8 degenerate points, used by ginf.py. Supports
# the LEDGER row "Theorem 108 and Theorem 108-rho" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import cypari2, math, json, sys
pari = cypari2.Pari(); pari.allocatemem(3*10**8)
P = pari
nf = P('nfinit(w^2+1)')
W = P('Mod(w, w^2+1)')

def build(r, s):
    s1, s2 = r*r - s*s, 2*r*s
    ab = s1*s1 - s2*s2
    e0 = int(P.core(abs(ab)))
    k = int(math.isqrt(abs(ab)//e0)); assert k*k*e0 == abs(ab)
    eps = 1 if ab > 0 else -1
    n = s1*s2*ab
    ap = -e0*s2*s2; cp = e0*s1*s1
    A4, B, C, D = ap, 4*ap, 6*ap, 4*ap
    q = P(e0*k) if eps == 1 else e0*k*W
    a1 = P(D)/q; a2 = C - P(D)**2/(4*q**2); a3 = 2*q*B; a4 = -4*q**2*A4; a6 = a2*a4
    EW = P.ellinit([a1, a2, a3, a4, a6], nf)
    b2 = a1**2 + 4*a2
    rr = -b2/12; ss = -a1/2; tt = -(a3 + rr*a1)/2
    chg = [1, rr, ss, tt]
    S = P.ellchangecurve(EW, chg)
    Acoef = S[3]; assert S[0] == 0 and S[1] == 0 and S[2] == 0 and S[4] == 0, S[:5]
    En = P.ellinit([0, 0, 0, -n*n, 0])
    # lambda^4 = A / (-n^2)
    ratio = Acoef / (-n*n)
    roots = P.nfroots(nf, P('x^4') - P.lift(ratio) if True else None)
    return dict(s1=s1, s2=s2, ab=ab, e0=e0, k=k, eps=eps, n=n, q=q, C=C, D=D, EW=EW, chg=chg, S=S, En=En,
                A=Acoef, roots=roots, ratio=ratio)

def toS_from_En(pt, lam):
    if len(pt) == 1: return pt
    return [lam**2*pt[0], lam**3*pt[1]]

def iS(pt):
    if len(pt) == 1: return pt
    return [-pt[0], W*pt[1]]

def xD_from_S(B, R):
    """x = V/U on D of the point R of S (None for the point mapping to u = oo)."""
    if len(R) == 1: return P(1)   # O on E_W <-> base point (u,v) = (0, q) <-> x = 1
    RW = P.ellchangepointinv(R, B['chg'])
    X, Y = RW[0], RW[1]
    q, C, D = B['q'], B['C'], B['D']
    if Y == 0:
        # 0/0 case of the inverse formula: solve x_W = (2q(v+q) + D u)/u^2 with v^2 = f(u) directly
        e0, s1, s2 = B['e0'], B['s1'], B['s2']; ap = -e0*s2*s2
        u = P('x')
        f = ap*u**4 + 4*ap*u**3 + 6*ap*u**2 + 4*ap*u + q**2
        v = (X*u**2 - D*u)/(2*q) - q
        pol = P.lift(v**2 - f)
        rts = [z for z in P.nfroots(nf, pol) if z != 0]
        good = []
        for z in rts:
            vz = P.subst(P.lift(v), 'x', z)
            Yz = (4*q**2*(vz+q) + 2*q*(D*z + C*z**2) - P(D)**2*z**2/(2*q))/z**3
            if Yz == Y: good.append(1 + z)
        assert len(good) == 1, (good, rts)
        return good[0]
    u = (2*q*(X + C) - P(D)**2/(2*q))/Y
    return 1 + u

def S_from_D(B, x, sgn):
    """map the point of D with V/U = x, e0*y = sgn*sqrt(...) (v = e0 y) to S."""
    u = x - 1
    q = B['q']
    v2 = B['e0']*B['s1']**2 - B['e0']*B['s2']**2*x**4
    if u == 0:
        if sgn == 1: return [0]
        EW = B['EW']; a1, a2, a3 = EW[0], EW[1], EW[2]
        return P.ellchangepoint([-a2, a1*a2 - a3], B['chg'])
    # v must be +-q here for degenerate points
    v = sgn*q
    assert v**2 == v2
    C, D = B['C'], B['D']
    Bc = 4*(-B['e0']*B['s2']**2); # B coefficient
    Xw = (2*q*(v+q) + D*u)/u**2
    Yw = (4*q**2*(v+q) + 2*q*(D*u + C*u**2) - P(D)**2*u**2/(2*q))/u**3
    R = P.ellchangepoint([Xw, Yw], B['chg'])
    return R

if __name__ == '__main__':
    B = build(2, 1)
    print(B['n'], B['e0'], B['A'], B['ratio'], B['roots'])
