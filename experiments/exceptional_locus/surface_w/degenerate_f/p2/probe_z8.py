# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# As probe_qi.py, but the conic coordinate X = x^4 lies in Q(zeta8): reaches 2-adic distances v_2(X - c) in (1/4)Z,
# where Lemma P2-5 predicts non-integer multiples of log 2. Base field F = Q(zeta8) (variable z = zeta8, i = z^2).
# Written with Claude (an AI model), agent p2proof, 23 Dec 2026. Tier D.
import sys, math, cmath, json
from fractions import Fraction as Fr
sys.path.insert(0, '../../degenerate_sym')
import geval
import cypari2
pari = cypari2.Pari(); pari.allocatemem(6*10**9); pari.set_real_precision(60)
CY = pari('polcyclo(8, z)'); NF0 = pari.nfinit(CY)
F = lambda s: pari('Mod(%s, polcyclo(8, z))' % s)
PR2 = pari.idealprimedec(NF0, 2)[0]
def v2F(e):
    e = pari.lift(e)
    return Fr(int(pari.nfeltval(NF0, e, PR2)), 4) if e != 0 else math.inf
def tower(Xz, d1z):
    v1 = pari('varhigher("y1")'); v2 = pari('varhigher("y2")')
    r1 = pari.rnfequation(NF0, v1**4 - Xz, 1)
    P1, zexp, k1 = r1[0], pari.lift(r1[1]), int(r1[2]); th = v1 - k1*zexp
    nf1 = pari.nfinit(P1)
    d1v = pari.lift(pari.Mod(pari.subst(d1z, 'z', zexp), P1))
    r2 = pari.rnfequation(nf1, v2**2 - d1v, 1)
    P, t1exp, k2 = r2[0], pari.lift(r2[1]), int(r2[2]); sq = v2 - k2*t1exp
    f = lambda e: pari.substpol(pari.lift(pari.Mod(pari.subst(e, v1, t1exp), P)), v2, pari('x'))
    return pari.substpol(P, v2, pari('x')), f(zexp), f(th), pari.substpol(sq, v2, pari('x'))
def run(r, s, X0s):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
    X0 = F(X0s); m = -2*a*b*(X0 + 2)/X0
    X = (4*(a**4 + b**4) - 4*a*b*m)/(m*m - 4*a*a*b*b); w = 2*a*b + m*X
    v = 3 + int(pari.valuation(r*s, 2))
    beta2 = F(-Fr(a*a, b*b).numerator)/Fr(a*a, b*b).denominator
    # c = 3 + 2i + O(4); v2(X - c) = v2(X - X0) chain: use the coarse class of X0 from center8.py (passed in)
    dn = int(pari.denominator(pari.content(pari.lift(X))))
    Xn = pari.lift(X*dn)
    d1 = pari.lift(2*a*a*X + 2*b*b)
    P, zz, th, sq = tower(Xn*dn**3, d1*dn*dn)
    rb = pari.polredbest(P, 1); P2_, amap = rb[0], pari.lift(rb[1])
    sub = lambda e: pari.lift(pari.Mod(pari.subst(e, 'x', amap), P2_))
    P = P2_; zz, th, sq = sub(zz), sub(th)/dn, sub(sq)/dn
    K = pari.nfinit(P); n = int(pari.poldegree(P))
    Mo = lambda e: pari.Mod(e, P)
    Z8 = Mo(zz); I = Z8**2; x1 = Mo(th); V1 = Mo(sq)
    inK = lambda e: pari.subst(pari.lift(e), 'z', Z8)
    Xp = inK(X); wp = inK(w)
    V2 = wp/(V1*x1**2); x2 = 1/x1
    assert pari.lift(I**2 + 1) == 0 and pari.lift(x1**4 - Xp) == 0
    assert pari.lift(V1**2 - (2*a*a*x1**4 + 2*b*b)) == 0 and pari.lift(V2**2 - (2*a*a*x2**4 + 2*b*b)) == 0
    A = 2*a*a; B = 4*A; C = 6*A; D = 4*A; q = 2*N
    a1 = pari(D)/q; a2 = C - pari(D)**2/(4*q*q); a3 = 2*q*B; b2 = a1*a1 + 4*a2
    a4 = -4*q*q*A; b4 = 2*a4 + a1*a3; c4 = b2*b2 - 24*b4
    ES = pari.ellinit([0, 0, 0, -27*c4, 0]); EK = pari.ellinit([0, 0, 0, -27*c4, 0], K)
    def fwd(x, V):
        u = x - 1
        Xw = (2*q*(V + q) + D*u)/u**2
        Yw = (4*q*q*(V + q) + 2*q*(D*u + C*u**2) - pari(D)**2*u**2/(2*q))/u**3
        return [36*Xw + 3*b2, 108*(2*Yw + a1*Xw + a3)]
    kap = list(pari.elladd(ES, fwd(pari(-1), pari(2*N)), fwd(pari(-1), pari(-2*N))))
    R1 = fwd(x1, V1); R2 = fwd(x2, V2)
    assert pari.ellisoncurve(EK, R1) and pari.ellisoncurve(EK, R2)
    mulI = lambda P_: P_ if len(P_) == 1 else [-P_[0], I*P_[1]]
    add = lambda P_, Q_: list(pari.elladd(EK, P_, Q_)); neg = lambda P_: P_ if len(P_) == 1 else [P_[0], -P_[1]]
    GQ = fwd(pari(-1), pari(2*N)); nrm = pari.ellheight(EK, GQ)/pari.ellheight(ES, GQ)
    psi = {}
    for cname in ('1', 'i'):
        tot = pari(0)
        for e1, e2, chi in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)):
            Pa = R1 if e1 == 1 else neg(R1); Qb = R2 if e2 == 1 else neg(R2)
            if cname == 'i': Qb = mulI(Qb)
            Kt = [0]
            if e1 == -1: Kt = add(Kt, kap)
            if e2 == -1: Kt = add(Kt, kap if cname == '1' else mulI(kap))
            Qt = add(add(Pa, Qb), Kt)
            tot += chi*(pari(0) if len(Qt) == 1 else pari.ellheight(EK, Qt))
        psi[cname] = float(tot/nrm)
    rho = a/abs(b); R = geval.Rho(rho); z8 = cmath.exp(1j*math.pi/4)
    roots = [complex(x) for x in pari.polroots(P)]
    ev = lambda pol, x: complex(pari.subst(pol, 'x', x))
    wl = pari.lift(w)
    arch = {'1': 0.0, 'i': 0.0}
    for xr in roots:
        om = ev(zz, xr)                       # sigma(zeta8)
        if abs(om - z8) < 1e-9: up, sgz = True, 1
        elif abs(om + z8) < 1e-9: up, sgz = True, -1
        elif abs(om - z8.conjugate()) < 1e-9: up, sgz = False, 1
        elif abs(om + z8.conjugate()) < 1e-9: up, sgz = False, -1
        else: raise ValueError(om)
        xa = ev(th, xr); v1 = ev(sq, xr); wv = complex(pari.subst(wl, 'z', om)); v2 = wv/(v1*xa*xa)
        z8s = sgz*(z8 if up else z8.conjugate())
        t = xa/z8s
        u1 = sgz*v1/(math.sqrt(2)*abs(b)); u2 = sgz*v2/(math.sqrt(2)*abs(b))
        sh1 = u1/cmath.sqrt(1 - rho*rho*t**4); sh2 = u2/cmath.sqrt(1 - rho*rho/t**4)
        assert abs(abs(sh1) - 1) < 1e-8 and abs(sh1.imag) < 1e-6 and abs(abs(sh2) - 1) < 1e-8 and abs(sh2.imag) < 1e-6, (sh1, sh2)
        sh1 = round(sh1.real); sh2 = round(sh2.real)
        gi = R.g(t, 1j, sh1, sh2); g1 = R.g(t, 1, sh1, sh2)
        arch['1'] += (-gi if up else gi)/n
        arch['i'] += g1/n
    rem = {c: psi[c] - arch[c] for c in psi}
    primes = sorted(set(int(p) for vv in (s1*s2, N) for p in pari.factor(vv)[0]) | {2})
    ident = {}
    for c in rem:
        L = [int(t) for t in pari.lindep([pari(rem[c])] + [pari.log(p) for p in primes])]
        ident[c] = dict(raw=L, coeff={p: (str(Fr(-L[j+1], L[0])) if L[0] else None) for j, p in enumerate(primes)})
    return dict(r=r, s=s, X0=X0s, v=v, n=n, v2XmX0=str(v2F(X - X0)), v2Xp1=str(v2F(X + 1)), v2Xb2=str(v2F(X - beta2)),
                psi=psi, arch=arch, rem=rem, ident=ident, primes=primes)
if __name__ == '__main__':
    r, s = int(sys.argv[1]), int(sys.argv[2])
    for X0s in sys.argv[3:]:
        print(json.dumps(run(r, s, X0s)), flush=True)
