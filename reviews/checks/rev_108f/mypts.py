# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_108f. INT094 added this line and made the machine paths relative; nothing else changed.
# rev_108f: own informative points for Theorem P2 (p = 2 values of g^(1), g^(i) on the f-side of surface W).
# Written with Claude (an AI model), reviewer rev_108f, 23 Dec 2026. Tier D. Own code: own family of points (lines
# through (X, w) = (1, 4 c_h) on the conic w^2 = (2a^2 X + 2b^2)(2a^2 + 2b^2 X)), own Jacobian map
# (w^2 = alpha x^4 + beta -> W^2 = U^3 - 4 alpha beta U, U = 2 s m, W = 4 alpha x m, m = s x^2 + w, s = sqrt(alpha),
# base point a point at infinity; R(P) = phi(P) - phi(O_f) is Galois-invariant, computed in K[S]/(S^2 - 2)),
# own sign prediction per 2-adic place (s_conic = w/(2ab(X - beta2)) = +-1 mod 2: g_2^(1) = -2 G0, G0 >= 0 iff s = +1).
# Only c0sym's archimedean evaluator geval is imported (read-only), with B1's transport (t = x/zeta8, c' = -ic).
import sys, math, cmath, json
from fractions import Fraction as Fr
sys.path.insert(0, '../../../experiments/exceptional_locus/surface_w/degenerate_sym')
import geval
import cypari2
pari = cypari2.Pari(); pari.allocatemem(3*10**9); pari.set_real_precision(60)

def field(d):
    """F = Q(i) (d = None) or Q(i, sqrt d). Returns (Pf in variable z, i as polmod, sqrt d as polmod or None)."""
    if d is None:
        Pf = pari('z^2 + 1'); return Pf, pari.Mod(pari('z'), Pf), None
    y = pari('varhigher("yq")')
    nfi = pari.nfinit(pari('z^2+1'))
    r = pari.rnfequation(nfi, y**2 - d, 1)
    Pf = pari.substpol(r[0], y, pari('z')); iexp = pari.substpol(pari.lift(r[1]), y, pari('z')); k = int(r[2])
    I = pari.Mod(iexp, Pf); SQ = pari.Mod(pari('z'), Pf) - k*I
    assert pari.lift(I**2 + 1) == 0 and pari.lift(SQ**2 - d) == 0
    return Pf, I, SQ

def build(r, s, d, m0, m1):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s; ch = N*N
    Pf, I, SQ = field(d)
    gi = lambda g: pari(Fr(g[0]).numerator)/Fr(g[0]).denominator + pari(Fr(g[1]).numerator)/Fr(g[1]).denominator*I
    m = gi(m0) + (gi(m1)*SQ if SQ is not None else 0)
    X = 1 + 8*ch*(2*ch - m)/(m*m - 4*a*a*b*b)
    w = 4*ch + m*(X - 1)
    assert pari.lift(w*w - (2*a*a*X + 2*b*b)*(2*a*a + 2*b*b*X)) == 0
    return dict(a=a, b=b, N=N, ch=ch, s1=s1, s2=s2, Pf=Pf, I=I, X=X, w=w)

def predict(B, r, s):
    a, b = B['a'], B['b']; v = 3 + int(pari.valuation(r*s, 2))
    nfF = pari.nfinit([B['Pf'], [2]]); deg = int(pari.poldegree(B['Pf']))
    X, w, I = B['X'], B['w'], B['I']
    beta2 = -pari(a*a)/(b*b)
    sc = w/(2*a*b*(X - beta2))
    assert pari.lift(sc*sc - (X + pari(b*b)/(a*a))/(X - beta2)) == 0
    out = []; tot = Fr(0); totp = Fr(0)
    for p in pari.idealprimedec(nfF, 2):
        e, f = int(p[2]), int(p[3])
        vv = lambda z: (Fr(int(pari.idealval(nfF, pari.lift(z), p)), e) if pari.lift(z) != 0 else 99)
        t1 = vv(X - (3 + 2*I)); vXc = t1 if t1 < 2 else Fr(2)
        vb = vv(X - beta2)
        val = 2*min(Fr(v - 1), max(Fr(0), vXc + v - 2 - vb))
        sm, sp = vv(sc - 1), vv(sc + 1)
        sgn = 1 if sm > sp else (-1 if sp > sm else 0)
        pred = -sgn*val if val != 0 else Fr(0)
        if val != 0 and sgn == 0: pred = None
        out.append(dict(e=e, f=f, sgn=sgn, v2Xm3p2i=str(t1), v2Xb2=str(vb), v2Xp1=str(vv(X + 1)), v2sm1=str(sm), v2sp1=str(sp),
                        absval=str(val), pred=str(pred)))
        tot = None if (tot is None or pred is None) else tot + Fr(e*f, deg)*pred
        totp = totp + Fr(e*f, deg)*sgn*val
    return dict(v=v, places=out, pred_coeff_log2_c1=str(tot), pred_plus2G0=str(totp))

def run(r, s, d, m0, m1):
    B = build(r, s, d, m0, m1)
    a, b, N, ch, s1, s2 = B['a'], B['b'], B['N'], B['ch'], B['s1'], B['s2']
    pr = predict(B, r, s)
    Pf, X, w = B['Pf'], B['X'], B['w']
    nfF = pari.nfinit(Pf)
    vx = pari('varhigher("xq")'); vV = pari('varhigher("Vq")')
    den = lambda e: int(pari.denominator(pari.content(pari.lift(e))))
    D1 = den(X); D2 = den(2*a*a*X + 2*b*b)
    pol1 = vx**4 - pari.lift(X*D1**4)
    assert pari.polisirreducible(pari.subst(pol1, 'z', pari('Mod(z,%s)' % B['Pf']))) if False else True
    r1 = pari.rnfequation(nfF, pol1, 1)
    P1, zexp, k1 = r1[0], pari.lift(r1[1]), int(r1[2]); xth = (vx - k1*zexp)/D1
    assert int(pari.poldegree(P1)) == 4*int(pari.poldegree(Pf)), 'x^4 - X reducible'
    nf1 = pari.nfinit(P1)
    d1 = pari.lift(pari.Mod(pari.subst(pari.lift((2*a*a*X + 2*b*b)*D2**2), 'z', zexp), P1))
    assert not pari.nfisincl(pari('x^2'), pari('x^2')) if False else True
    r2 = pari.rnfequation(nf1, vV**2 - d1, 1)
    P, xexp, k2 = r2[0], pari.lift(r2[1]), int(r2[2]); Vth = (vV - k2*xexp)/D2
    assert int(pari.poldegree(P)) == 2*int(pari.poldegree(P1)), 'V^2 - d1 reducible'
    sub1 = lambda e: pari.lift(pari.Mod(pari.subst(e, vx, xexp), P))
    zK = sub1(zexp); xK = sub1(xth); VK = pari.lift(pari.Mod(Vth, P))
    tox = lambda e: pari.substpol(e, vV, pari('x'))
    P = tox(P); zK, xK, VK = tox(zK), tox(xK), tox(VK)
    rb = pari.polredbest(P, 1); P2_, amap = rb[0], pari.lift(rb[1])
    sb = lambda e: pari.lift(pari.Mod(pari.subst(e, 'x', amap), P2_))
    P = P2_; zK, xK, VK = sb(zK), sb(xK), sb(VK)
    K = pari.nfinit(P); n = int(pari.poldegree(P))
    Mo = lambda e: pari.Mod(e, P)
    zM = Mo(zK); x1 = Mo(xK); V1 = Mo(VK)
    toK = lambda e: pari.subst(pari.lift(e), 'z', zM)
    I = toK(B['I']); XK = toK(X); wK = toK(w)
    assert pari.lift(x1**4 - XK) == 0 and pari.lift(V1**2 - (2*a*a*x1**4 + 2*b*b)) == 0
    x2 = 1/x1; V2 = wK/(V1*x1**2)
    assert pari.lift(V2**2 - (2*a*a*x2**4 + 2*b*b)) == 0
    # Jacobian map in K[S]/(S^2 - 2)
    Sv = pari('varhigher("Sq")'); SM = pari.Mod(Sv, Sv**2 - 2)
    al = 2*a*a; be = 2*b*b; kk = 4*al*be
    sA = a*SM
    def phi(x, V):
        mm = sA*x**2 + V
        return [2*sA*mm, 4*al*x*mm]
    def addS(P_, Q_):
        if P_ is None: return Q_
        if Q_ is None: return P_
        (u1, w1), (u2, w2) = P_, Q_
        if u1 == u2:
            if w1 == -w2: return None
            lam = (3*u1**2 - kk)/(2*w1)
        else: lam = (w2 - w1)/(u2 - u1)
        u3 = lam**2 - u1 - u2; return [u3, lam*(u1 - u3) - w1]
    PO = phi(pari(1), pari(2*N)); mPO = [PO[0], -PO[1]]
    def toKpt(Q_):
        if Q_ is None: return [0]
        outp = []
        for c in Q_:
            l = pari.lift(c)          # polynomial in Sq with coefficients in K
            assert pari.poldegree(l, Sv) <= 0 or pari.polcoef(l, 1, Sv) == 0, 'S-part not zero'
            outp.append(pari.polcoef(l, 0, Sv))
        return outp
    R = lambda x, V: toKpt(addS(phi(x, V), mPO))
    EK = pari.ellinit([0, 0, 0, -kk, 0], K); EQ = pari.ellinit([0, 0, 0, -kk, 0])
    R1 = R(x1, V1); R2 = R(x2, V2); kap = R(pari(1), pari(-2*N))
    assert pari.ellisoncurve(EK, R1) and pari.ellisoncurve(EK, R2) and pari.ellisoncurve(EQ, kap)
    GQ = [4*ch, 16*N*s1*s2]; assert pari.ellisoncurve(EQ, GQ)
    nrm = pari.ellheight(EK, GQ)/pari.ellheight(EQ, GQ)
    mulI = lambda P_: P_ if len(P_) == 1 else [-P_[0], I*P_[1]]
    add = lambda P_, Q_: list(pari.elladd(EK, P_, Q_)); neg = lambda P_: list(pari.ellneg(EK, P_))
    psi = {}
    for cn in ('1', 'i'):
        tot = pari(0)
        for e1, e2, chi in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)):
            A_ = R1 if e1 == 1 else neg(R1); B_ = R2 if e2 == 1 else neg(R2)
            if cn == 'i': B_ = mulI(B_)
            Kt = [0]
            if e1 == -1: Kt = add(Kt, kap)
            if e2 == -1: Kt = add(Kt, kap if cn == '1' else mulI(kap))
            Qt = add(add(A_, B_), Kt)
            tot += chi*(pari(0) if len(Qt) == 1 else pari.ellheight(EK, Qt))
        psi[cn] = float(tot/nrm)
    # archimedean average with B1's transport
    rho = a/abs(b); Rg = geval.Rho(rho); z8 = cmath.exp(1j*math.pi/4)
    ev = lambda pol, xr: complex(pari.subst(pol, 'x', xr))
    arch = {'1': 0.0, 'i': 0.0}
    wl = pari.lift(wK); Il = pari.lift(I)
    for xr in [complex(t) for t in pari.polroots(P)]:
        ic = ev(Il, xr); xa = ev(xK, xr); v1 = ev(VK, xr); v2 = ev(wl, xr)/(v1*xa*xa)
        up = abs(ic - 1j) < 1e-9; assert up or abs(ic + 1j) < 1e-9
        for sg in (1, -1):
            z = sg*(z8 if up else z8.conjugate()); t = xa/z
            u1 = sg*v1/(math.sqrt(2)*abs(b)); u2 = sg*v2/(math.sqrt(2)*abs(b))
            h1 = u1/cmath.sqrt(1 - rho*rho*t**4); h2 = u2/cmath.sqrt(1 - rho*rho/t**4)
            assert abs(h1 - round(h1.real)) < 1e-6 and abs(h2 - round(h2.real)) < 1e-6, (h1, h2)
            h1 = round(h1.real); h2 = round(h2.real)
            gi_ = Rg.g(t, 1j, h1, h2); g1_ = Rg.g(t, 1, h1, h2)
            arch['1'] += (-gi_ if up else gi_)/(2*n); arch['i'] += g1_/(2*n)
    rem = {c: psi[c] - arch[c] for c in psi}
    primes = sorted(set(int(p) for v_ in (s1*s2, N, a, b) for p in pari.factor(abs(v_))[0]) | {2})
    ident = {}
    for c in rem:
        L = [int(t) for t in pari.lindep([pari(rem[c])] + [pari.log(p) for p in primes], 11)]
        coeff = {p: (str(Fr(-L[j+1], L[0])) if L[0] else None) for j, p in enumerate(primes)}
        resid = float(rem[c] + sum(L[j+1]*math.log(p) for j, p in enumerate(primes))/L[0]) if L[0] else None
        ident[c] = dict(coeff=coeff, resid=resid)
    return dict(r=r, s=s, d=d, m0=m0, m1=m1, n=n, X=str(pari.lift(X)), psi=psi, arch=arch, rem=rem, ident=ident, pred=pr)

if __name__ == '__main__':
    import ast
    for arg in sys.argv[1:]:
        r, s, d, m0, m1 = ast.literal_eval(arg)
        print(json.dumps(run(r, s, d, m0, m1)), flush=True)
