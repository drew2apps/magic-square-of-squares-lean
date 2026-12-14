# Written with Claude (an AI model). Tier D. Uniform (all tau) version of hside_B: over Q(i)(t) (r = t, s = 1),
# compute the images in E_a, E_b, E_c of pi_H*(B_c) (c = 1, i) and test whether they are O identically.
import sys
sys.argv = ['x', '0']
sys.path.insert(0, '.')
from step3_symbolic import *      # t-model: s1, s2, ab, m, q = ab, A4, Bq, C, D, a1.., rr, ss, tt, AS, add, mul, iS, xD, W
from hside import qa as _qa_unused
def Wadd(E, Pt, Qt):
    # generic chord-tangent for long Weierstrass [a1,a2,a3,a4,a6]
    a1_, a2_, a3_, a4_, a6_ = E
    if len(Pt) == 1: return Qt
    if len(Qt) == 1: return Pt
    x1, y1 = Pt; x2, y2 = Qt
    if x1 == x2:
        if y1 + y2 + a1_*x2 + a3_ == 0: return [0]
        lam = (3*x1**2 + 2*a2_*x1 + a4_ - a1_*y1)/(2*y1 + a1_*x1 + a3_)
    else:
        lam = (y2 - y1)/(x2 - x1)
    nu = y1 - lam*x1
    x3 = lam**2 + a1_*lam - a2_ - x1 - x2
    y3 = -(lam + a1_)*x3 - nu - a3_
    return [x3, y3]
def Wneg(E, Pt): return Pt if len(Pt) == 1 else [Pt[0], -Pt[1] - E[0]*Pt[0] - E[4-2]] if False else (Pt if len(Pt) == 1 else [Pt[0], -Pt[1] - E[0]*Pt[0] - E[2]])
def Wmul(E, Pt, k):
    if k < 0: return Wmul(E, Wneg(E, Pt), -k)
    R = [0]
    for _ in range(k): R = Wadd(E, R, Pt)
    return R
def onW(E, Pt):
    if len(Pt) == 1: return True
    a1_, a2_, a3_, a4_, a6_ = E; x, y = Pt
    return y**2 + a1_*x*y + a3_*y - (x**3 + a2_*x**2 + a4_*x + a6_) == 0
# D <-> S in the t-model
def D_to_S(x, v):
    u = x - 1
    if u == 0:
        if v == q: return [0]
        return to_S(-a2, a1*a2 - a3)
    XW = (2*q*(v+q) + D*u)/u**2
    YW = (4*q**2*(v+q) + 2*q*(D*u + C*u**2) - D**2*u**2/(2*q))/u**3
    return to_S(XW, YW)
def S_to_D(R):
    if len(R) == 1: return (P(1), q)
    X = R[0] + rr; Y = R[1] + ss*R[0] + tt
    Nu = 2*q*(X + C) - D**2/(2*q)
    if Y == 0 and Nu == 0: u = (X*D/(2*q**2) + Bq)/(X**2/(4*q**2) - A4)
    else: u = Nu/Y
    if u == 0: return (P(1), -q)
    return (1 + u, -q + u*(u*X - D)/(2*q))
# H-side curves over Q(i)(t)
g1coef = None
Ea_q = P(ab)
gpol_coeffs = (-m**2, s1**4 + s2**4, -m**2)   # g(X) = -m^2 X^4 + (s1^4+s2^4) X^2 - m^2
# g(1+u) coefficients
uu = P('u')
gu = -m**2*(1+uu)**4 + (s1**4 + s2**4)*(1+uu)**2 - m**2
Aa, Ba, Ca, Da = [P.polcoef(gu, k, 'u') for k in (4, 3, 2, 1)]
assert P.polcoef(gu, 0, 'u') == Ea_q**2
qa_ = Ea_q
Ea = [Da/qa_, Ca - Da**2/(4*qa_**2), 2*qa_*Ba, -4*qa_**2*Aa, (Ca - Da**2/(4*qa_**2))*(-4*qa_**2*Aa)]
Eb = [P(0), 2*W*m*m, P(0), -ab*ab*m*m, -2*W*ab*ab*m**4]
Ec = [P(0), -2*W*m*m, P(0), -ab*ab*m*m, 2*W*ab*ab*m**4]
def qa(z):
    x, w = z; X = x**2; u = X - 1
    if u == 0:
        if w == qa_: return [0]
        return [-Ea[1], Ea[0]*Ea[1] - Ea[2]]
    XW = (2*qa_*(w+qa_) + Da*u)/u**2
    YW = (4*qa_**2*(w+qa_) + 2*qa_*(Da*u + Ca*u**2) - Da**2*u**2/(2*qa_))/u**3
    return [XW, YW]
def qbc(z, which):
    x, w = z; X = x**2; yC = w*x; u = X - 1/X
    sg = 1 if which == 'b' else -1
    V = yC*(1 + sg*W/X**3)/(u + sg*W)
    return [-m*m*u, m*m*V]
def H_of_pair(R1, R2):
    x1, v1 = S_to_D(R1); x2, v2 = S_to_D(R2)
    assert x1*x2 == 1
    y1 = v1/ab; y2 = v2/ab
    return (x1, ab*x1**2*y1*y2)
deg = [D_to_S(x, sg*q) for x in [P(1), P(-1), W, -W] for sg in [1, -1]]
for R in deg: assert oncurve(R)
pairs = [(R1, R2) for R1 in deg for R2 in deg if S_to_D(R1)[0]*S_to_D(R2)[0] == 1]
print('degenerate pairs:', len(pairs))
def isO(R): return len(R) == 1
for cname, cm in [('1', lambda R: R), ('i', iS)]:
    phi = [(R1, R2) for (R1, R2) in pairs if isO(add(R1, cm(R2)))]
    mult = 4 // len(phi)
    div = [(mult, R1, R2) for (R1, R2) in phi] + [(-1, R1, R2) for (R1, R2) in pairs if isO(R1)] + [(-1, R1, R2) for (R1, R2) in pairs if isO(R2)]
    assert sum(d[0] for d in div) == 0
    for j, E in (('a', Ea), ('b', Eb), ('c', Ec)):
        tot = [0]
        for (k, R1, R2) in div:
            z = H_of_pair(R1, R2)
            pt = qa(z) if j == 'a' else qbc(z, j)
            assert onW(E, pt), (j, pt)
            tot = Wadd(E, tot, Wmul(E, pt, k))
        print('c =', cname, ' image in E_%s:' % j, 'O (identically)' if isO(tot) else tot)
