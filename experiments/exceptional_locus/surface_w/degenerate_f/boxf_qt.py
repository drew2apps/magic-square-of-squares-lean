# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# Exact small-box algebra over Q(t) for the f-side (Theorem 108-f kill test). tau = t + i (r = t, s = 1; the forms are
# homogeneous so t = r/s covers every tau). D_f: 2v^2 = b^2 + a^2 x^4, V = 2v, base point O = (1, 2N); short model
# y^2 = x^3 - 27 c4 x; G_f := image of (i, +2N). For alpha in a box and T in E[2]: is alpha G_f + T real (x_D xbar_D = 1)
# identically in t, or for some rational t > 1?  Model of review_r3c's r_box16.py (E_n side), redone for D_f in PARI.
# Written with Claude (an AI model), agent B1, 23 Dec 2026. Tier D.
import cypari2, sys, json, time
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
W = pari('w'); T_ = pari('t')          # w created before t: w has higher priority (polynomials in w over Q(t))
MOD = pari('w^2+1')
def gi(z): return pari.Mod(z, MOD)
I = gi(W)
t = T_
s1 = t**2 - 1; s2 = 2*t; a = s1 + s2; b = s1 - s2; N = t**2 + 1
A = 2*a*a; B = 4*A; C = 6*A; D = 4*A; q = 2*N
a1 = D/q; a2 = C - D**2/(4*q*q); a3 = 2*q*B; a4 = -4*q*q*A; a6 = a2*a4
b2 = a1*a1 + 4*a2; b4 = 2*a4 + a1*a3; c4 = b2*b2 - 24*b4
A4 = -27*c4
def simp(z):
    z = gi(z); l = pari.lift(z)
    return gi(pari.simplify(l))
def fwd(x, V):
    u = x - 1
    X = (2*q*(V + q) + D*u)/u**2
    Y = (4*q*q*(V + q) + 2*q*(D*u + C*u**2) - D**2*u**2/(2*q))/u**3
    return [simp(36*X + 3*b2), simp(108*(2*Y + a1*X + a3))]
ZERO = None
def iszero(z): return pari.lift(gi(z)) == 0
def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if iszero(x1 - x2):
        if iszero(y1 + y2): return None
        lam = (3*x1**2 + A4)/(2*y1)
    else: lam = (y2 - y1)/(x2 - x1)
    lam = simp(lam); x3 = simp(lam**2 - x1 - x2); return [x3, simp(lam*(x1 - x3) - y1)]
def neg(P): return None if P is None else [P[0], simp(-P[1])]
def mul(P, k):
    if k < 0: return mul(neg(P), -k)
    R = None; Bp = P
    while k:
        if k & 1: R = add(R, Bp)
        Bp = add(Bp, Bp); k >>= 1
    return R
def mI(P): return None if P is None else [simp(-P[0]), simp(I*P[1])]
def conjz(z):
    l = pari.lift(gi(z)); return gi(pari.substpol(l, W, -W)) if False else gi(pari.subst(l, 'w', -W))
def xD(P):
    if P is None: return gi(1)
    X = (P[0] - 3*b2)/36; Y = (P[1]/108 - a1*X - a3)/2
    X = simp(X); Y = simp(Y)
    Nu = simp(2*q*(X + C) - D**2/(2*q))
    if iszero(Y) and iszero(Nu):
        return simp(1 + (X*D/(2*q*q) + B)/(X*X/(4*q*q) - A))
    return simp(1 + Nu/Y)
def main(K):
    m2 = -A4; ok = pari.issquare(m2)
    m = pari.sqrt(m2) if False else None
    # m^2 = -A4 is a square in Q[t]: find it
    m = pari.polcoef(pari.sqrtn(m2, 2), 0) if False else None
    fm = pari.factor(m2)
    m = pari(1)
    for i in range(len(fm[0])):
        e = int(fm[1][i]); assert e % 2 == 0; m = m*fm[0][i]**(e//2)
    lc = pari.pollead(m2) / pari.pollead(m**2) if pari.poldegree(m2, 't') > 0 else m2/m**2
    assert pari.issquare(lc); m = m*pari.sqrtint(pari.numerator(lc))/pari.sqrtint(pari.denominator(lc))
    assert pari.simplify(m*m - m2) == 0
    G = fwd(I, 2*N)
    # checks: G on curve; conj G = iG; degenerate images
    assert iszero(G[1]**2 - G[0]**3 - A4*G[0])
    cG = [conjz(G[0]), conjz(G[1])]; iG = mI(G)
    assert iszero(cG[0] - iG[0]) and iszero(cG[1] - iG[1]), 'conj G != iG'
    Ts = [None, [gi(0), gi(0)], [gi(m), gi(0)], [gi(-m), gi(0)]]
    out = []
    for aa in range(-K, K+1):
        for bb in range(-K, K+1):
            base = add(mul(G, aa), mul(iG, bb))
            for j, Tj in enumerate(Ts):
                P = add(base, Tj); x = xD(P)
                # rational t > 1 where a denominator of P or x_D vanishes (generic formula not valid there)
                bad = set()
                for z in ([] if P is None else P) + [x]:
                    l = pari.lift(gi(z))
                    for k in range(2):
                        cz = pari.polcoef(l, k, 'w'); dz = pari.denominator(pari.simplify(cz))
                        if pari.poldegree(dz, 't') > 0:
                            fl = pari.factor(dz)
                            for ii in range(len(fl[0])):
                                f = fl[0][ii]
                                if pari.poldegree(f, 't') == 1:
                                    rt = -pari.polcoef(f, 0)/pari.polcoef(f, 1)
                                    if rt > 1: bad.add(str(rt))
                if bad: print('denominator root t > 1 at', aa, bb, j, sorted(bad), flush=True)
                e = pari.lift(simp(x*conjz(x) - 1))
                if e == 0: out.append(dict(a=aa, b=bb, T=j, identically_real=True)); continue
                # e is a polynomial in w over Q(t) of degree <= 1 in w: real and imaginary parts must vanish
                re = pari.polcoef(e, 0, 'w'); im = pari.polcoef(e, 1, 'w')
                nums = [pari.numerator(pari.simplify(z)) for z in (re, im) if pari.simplify(z) != 0]
                g = nums[0]
                for z in nums[1:]: g = pari.gcd(g, z)
                roots = []
                if pari.poldegree(g, 't') > 0:
                    fl = pari.factor(g)
                    for i in range(len(fl[0])):
                        f = fl[0][i]
                        if pari.poldegree(f, 't') == 1:
                            roots.append(str(-pari.polcoef(f, 0)/pari.polcoef(f, 1)))
                out.append(dict(a=aa, b=bb, T=j, identically_real=False, deg=int(pari.poldegree(g, 't')), rational_roots=roots))
    return out
if __name__ == '__main__':
    K = int(sys.argv[1]); t0 = time.time()
    res = main(K)
    print('identically real:', [(r['a'], r['b'], r['T']) for r in res if r['identically_real']])
    print('with rational roots:', [(r['a'], r['b'], r['T'], r['rational_roots']) for r in res if r.get('rational_roots')])
    print('with a rational root t > 1:', [(r['a'], r['b'], r['T'], r['rational_roots']) for r in res if any(pari(z) > 1 for z in r.get('rational_roots', []))])
    print('cases', len(res), 'time', round(time.time() - t0, 1))
    json.dump(res, open(f'./boxf_qt_K{K}.json', 'w'), indent=1)
def degenerate_identities():
    """identically in t: x_D of {0,1,i,1+i}G_f + {O,T1} and of (1+i)G_f; (1+i)G_f = (36 c_h + 3b2, ...) i.e. x = c_h on the
    model y^2 = x^3 - (ab)^2 x after the scaling of the short model."""
    G = fwd(I, 2*N); iG = mI(G); T1 = [gi(0), gi(0)]
    out = {}
    for name, P in (('O', None), ('G', G), ('iG', iG), ('(1+i)G', add(G, iG)), ('T1', T1), ('G+T1', add(G, T1)),
                    ('iG+T1', add(iG, T1)), ('(1+i)G+T1', add(add(G, iG), T1))):
        out[name] = str(pari.lift(xD(P)))
    # Weierstrass x of (1+i)G over Q(t) divided by the scale u^2 with A4 = -(u^2 ab)^2 ... report X/(c_h) ratio
    P = add(G, iG); out['x((1+i)G)'] = str(pari.factor(pari.numerator(pari.simplify(pari.lift(P[0])))))
    out['A4'] = str(pari.factor(A4))
    return out
