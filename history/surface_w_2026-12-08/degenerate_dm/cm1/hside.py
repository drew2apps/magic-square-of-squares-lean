# Written with Claude (an AI model). Tier D.
# Explicit H-side of the sharper DM argument (R3b). Per fibre tau = r + is, over K = Q(i) (nf in w):
#   D_ab: ab*y^2 = s1^2 - s2^2 x^4 (x = V/U), base point P0 = (x=1, y=1); E = S (short model y^2 = x^3 + A x).
#   Y = {(P1,P2): x(P1) x(P2) = 1};  H: w^2 = h(x) = (s1^2 - s2^2 x^4)(s1^2 x^4 - s2^2), pi_H(P1,P2) = (x1, ab x1^2 y1 y2).
#   Jac(H) ~ E_a x E_b x E_c over K:
#     E_a: W^2 = g(X) = (s1^2 - s2^2 X^2)(s1^2 X^2 - s2^2), q_a(x,w) = (x^2, w)              (degree 2)
#     C2 : y^2 = X g(X), p(x,w) = (x^2, x w); u = X - 1/X; g(X) = X^2 (ab^2 - m^2 u^2)
#     E_b: V^2 = (ab^2 - m^2 u^2)(u - 2i), V = y (1 + i/X^3)/(u + i)                          (H -> E_b degree 4)
#     E_c: V^2 = (ab^2 - m^2 u^2)(u + 2i), V = y (1 - i/X^3)/(u - i)                          (H -> E_c degree 4)
import sys, math
import cypari2
P = cypari2.Pari(); P.allocatemem(2*10**9)
nf = P('nfinit(w^2+1)')
W = P('Mod(w, w^2+1)')

def setup(r, s):
    F = {}
    s1, s2 = r*r - s*s, 2*r*s; ab = s1*s1 - s2*s2; m = s1*s2; n = m*ab
    F.update(r=r, s=s, s1=s1, s2=s2, ab=ab, m=m, n=n)
    A4 = P(-ab*s2*s2); Bq = 4*A4; C = 6*A4; Dq = 4*A4; q = P(ab)
    a1 = Dq/q; a2 = C - Dq**2/(4*q**2); a3 = 2*q*Bq; a4 = -4*q**2*A4; a6 = a2*a4
    EW = P.ellinit([a1, a2, a3, a4, a6], nf)
    b2 = a1**2 + 4*a2; rr = -b2/12; ss = -a1/2; tt = -(a3 + rr*a1)/2
    chg = [1, rr, ss, tt]; S = P.ellchangecurve(EW, chg)
    F.update(A4=A4, Bq=Bq, C=C, Dq=Dq, q=q, EW=EW, chg=chg, S=S, a1=a1, a2=a2, a3=a3)
    # E_a: quartic g(X) with point (1, ab): Washington with X = 1 + u
    gc = [-m*m, 0, s1**4 + s2**4, 0, -m*m]   # coefficients of X^4..X^0
    # g(1+u) = A u^4 + B u^3 + C u^2 + D u + q^2
    pol = P('Pol(%s, X)' % str(gc).replace(' ', ''))
    g1 = P.subst(pol, 'X', P('1+X'))
    Aa, Ba, Ca, Da, ea = [P.polcoef(g1, k, 'X') for k in (4, 3, 2, 1, 0)]
    qa = P(ab); assert ea == qa**2
    aa1 = Da/qa; aa2 = Ca - Da**2/(4*qa**2); aa3 = 2*qa*Ba; aa4 = -4*qa**2*Aa; aa6 = aa2*aa4
    Ea = P.ellinit([aa1, aa2, aa3, aa4, aa6], nf)
    F.update(Ea=Ea, Aa=Aa, Ba=Ba, Ca=Ca, Da=Da, qa=qa, gpol=pol)
    # E_b, E_c in Weierstrass form Y^2 = U^3 + (+-2i m^2) U^2 - ab^2 m^2 U - (+-2i) ab^2 m^4, U = -m^2 u, Y = m^2 V
    Eb = P.ellinit([0, 2*W*m*m, 0, -ab*ab*m*m, -2*W*ab*ab*m**4], nf)
    Ec = P.ellinit([0, -2*W*m*m, 0, -ab*ab*m*m, 2*W*ab*ab*m**4], nf)
    F.update(Eb=Eb, Ec=Ec)
    return F

def D_to_S(F, x, v):
    """point of D_ab with x = V/U and v = ab*y (U = 1) -> S. (x=1, v=q) -> O."""
    q, C, Dq, Bq = F['q'], F['C'], F['Dq'], F['Bq']
    u = x - 1
    if u == 0:
        if v == q: return [0]
        return P.ellchangepoint([-F['a2'], F['a1']*F['a2'] - F['a3']], F['chg'])
    XW = (2*q*(v+q) + Dq*u)/u**2
    YW = (4*q**2*(v+q) + 2*q*(Dq*u + C*u**2) - Dq**2*u**2/(2*q))/u**3
    return P.ellchangepoint([XW, YW], F['chg'])

def S_to_D(F, R):
    """S-point -> (x, v) on D_ab."""
    q, C, Dq, Bq, A4 = F['q'], F['C'], F['Dq'], F['Bq'], F['A4']
    if len(R) == 1: return (P(1), q)
    RW = P.ellchangepointinv(R, F['chg']); X, Y = RW[0], RW[1]
    Nu = 2*q*(X + C) - Dq**2/(2*q)
    if Y == 0 and Nu == 0:
        u = (X*Dq/(2*q**2) + Bq)/(X**2/(4*q**2) - A4)
    elif Y == 0:
        raise ValueError('u = oo')
    else:
        u = Nu/Y
    if u == 0:
        # base point or its partner
        return (P(1), q if len(R) == 1 else -q)
    v = -q + u*(u*X - Dq)/(2*q)
    return (1 + u, v)

def H_of_pair(F, R1, R2):
    x1, v1 = S_to_D(F, R1); x2, v2 = S_to_D(F, R2)
    assert x1*x2 == 1, (x1, x2)
    ab = F['ab']; y1 = v1/ab; y2 = v2/ab
    return (x1, ab*x1**2*y1*y2)

def qa(F, z):
    x, w = z; X = x**2
    u = X - 1
    qq = F['qa']
    if u == 0:
        if w == qq: return [0]
        Ea = F['Ea']; return [-Ea[1], Ea[0]*Ea[1] - Ea[2]]
    XW = (2*qq*(w+qq) + F['Da']*u)/u**2
    YW = (4*qq**2*(w+qq) + 2*qq*(F['Da']*u + F['Ca']*u**2) - F['Da']**2*u**2/(2*qq))/u**3
    return [XW, YW]

def qbc(F, z, which):
    x, w = z; X = x**2; yC = w*x; u = X - 1/X; m = F['m']
    sg = 1 if which == 'b' else -1
    V = yC*(1 + sg*W/X**3)/(u + sg*W)
    return [-m*m*u, m*m*V]

def check_H_point(F, z):
    x, w = z; s1, s2 = F['s1'], F['s2']
    return w**2 == (s1**2 - s2**2*x**4)*(s1**2*x**4 - s2**2)
