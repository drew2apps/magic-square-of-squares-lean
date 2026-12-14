# Written with Claude (an AI model). Tier D.
# Step 3 (symbolic part): with r = t, s = 1 (t = r/s), use the model ab*y^2 = s1^2 U^4 - s2^2 V^4 (isomorphic over Q(i)
# to D, same x = V/U), so q = ab is a polynomial and the base point (1:1) is rational. Compute G = image of the
# degenerate point x = i (v = +q) on S over Q(i)(t), then for alpha in a box and T in E[2] decide whether
# N(x(alpha G + T)) = 1 identically in t, and if not, list the rational roots t > 1 of the numerator.
import cypari2, sys, json, time
P = cypari2.Pari(); P.allocatemem(4*10**9)
P('nfinit(w^2+1)')  # create w before t (w has higher priority)
W = P('Mod(w, w^2+1)')
t = P('t')
r, s = t, P(1)
s1 = r**2 - s**2; s2 = 2*r*s; ab = s1**2 - s2**2; m = s1*s2
A4 = -ab*s2**2; Bq = 4*A4; C = 6*A4; D = 4*A4; q = ab
a1 = D/q; a2 = C - D**2/(4*q**2); a3 = 2*q*Bq; a4 = -4*q**2*A4; a6 = a2*a4
b2 = a1**2 + 4*a2
rr = -b2/12; ss = -a1/2; tt = -(a3 + rr*a1)/2
# short model coefficients by hand: x_W = x_S + rr, y_W = y_S + ss*x_S + tt
EW = P.ellinit([a1, a2, a3, a4, a6])
S = P.ellchangecurve(EW, [1, rr, ss, tt])
AS = S[3]
print('S:', S[0], S[1], S[2], 'A =', P.factor(AS) if P.type(AS) != 't_INT' else AS, 'a6 =', S[4], flush=True)

def to_S(XW, YW):
    return [XW - rr, YW - ss*(XW - rr) - tt]

def deg_point(x, sgn):
    u = x - 1; v = sgn*q
    XW = (2*q*(v+q) + D*u)/u**2
    YW = (4*q**2*(v+q) + 2*q*(D*u + C*u**2) - D**2*u**2/(2*q))/u**3
    return to_S(XW, YW)

def add(Pt, Qt):
    # generic chord-tangent on y^2 = x^3 + A x over Q(i)(t)
    if len(Pt) == 1: return Qt
    if len(Qt) == 1: return Pt
    x1, y1 = Pt; x2, y2 = Qt
    if x1 == x2:
        if y1 + y2 == 0: return [0]
        lam = (3*x1**2 + AS)/(2*y1)
    else:
        lam = (y2 - y1)/(x2 - x1)
    x3 = lam**2 - x1 - x2
    return [x3, lam*(x1 - x3) - y1]
def neg(Pt): return Pt if len(Pt) == 1 else [Pt[0], -Pt[1]]
def mul(Pt, k):
    if k < 0: return mul(neg(Pt), -k)
    R = [0]; B_ = Pt
    while k:
        if k & 1: R = add(R, B_)
        B_ = add(B_, B_); k >>= 1
    return R
def iS(Pt): return Pt if len(Pt) == 1 else [-Pt[0], W*Pt[1]]
def oncurve(Pt): return len(Pt) == 1 or Pt[1]**2 - Pt[0]**3 - AS*Pt[0] == 0

def xD(R):
    if len(R) == 1: return P(1)
    XW = R[0] + rr; YW = R[1] + ss*R[0] + tt
    Nu = 2*q*(XW + C) - D**2/(2*q)
    if YW == 0 and Nu == 0:
        return 1 + (XW*D/(2*q**2) + Bq)/(XW**2/(4*q**2) - A4)
    return 1 + Nu/YW

def re_im(z):
    z = P.lift(P(z))
    if str(P.type(z)) == 't_POL' and P.variable(z) == P('w'):
        return P.polcoef(z, 0, 'w'), P.polcoef(z, 1, 'w')
    return z, P(0)

if __name__ == '__main__':
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    G = deg_point(W, 1); assert oncurve(G)
    iG = iS(G)
    # torsion E[2] on S: (0,0), (+-sqrt(-AS), 0); -AS = -(4 ab^2 m^2) -> roots +-2 i ab m
    T = [[0], [P(0), P(0)], [2*W*ab*m, P(0)], [-2*W*ab*m, P(0)]]
    for z in T: assert oncurve(z), z
    # degenerate images, in terms of G
    degen = {}
    for x in [P(1), P(-1), W, -W]:
        for sg in [1, -1]:
            if x == 1 and sg == 1: degen[(str(x), sg)] = [0]; continue
            if x == 1 and sg == -1:
                Rp = to_S(-a2, a1*a2 - a3)
            else:
                Rp = deg_point(x, sg)
            assert oncurve(Rp)
            degen[(str(x), sg)] = Rp
    out = []
    t0 = time.time()
    for a in range(-K, K+1):
        for b in range(-K, K+1):
            base = add(mul(G, a), mul(iG, b))
            for ti, Tt in enumerate(T):
                R = add(base, Tt)
                x = xD(R)
                X, Y = re_im(x)
                F = P.numerator(X**2 + Y**2 - 1)
                which = [k for k, v in degen.items() if str(v) == str(R)]
                if F == 0:
                    out.append(dict(a=a, b=b, T=ti, identically_real=True, degenerate=which)); 
                    print(a, b, ti, 'IDENTICALLY REAL', which, flush=True); continue
                # rational roots t > 1
                fac = P.factor(F)
                roots = []
                for j in range(len(fac[0])):
                    f = fac[0][j]
                    if P.poldegree(f, 't') == 1:
                        rt = -P.polcoef(f, 0, 't')/P.polcoef(f, 1, 't')
                        if rt > 1: roots.append(str(rt))
                out.append(dict(a=a, b=b, T=ti, identically_real=False, degF=int(P.poldegree(F, 't')), rational_roots_gt1=roots))
                print(a, b, ti, 'deg', int(P.poldegree(F, 't')), 'roots>1:', roots, round(time.time()-t0, 1), flush=True)
    json.dump(out, open('step3_symbolic_K%d.json' % K, 'w'), indent=1)
