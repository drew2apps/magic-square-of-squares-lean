# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# Informative points for the p = 2 term: (x, w) on H_f: w^2 = (2a^2 x^4 + 2b^2)(2a^2 + 2b^2 x^4) is a conic in X = x^4
# (w = 2ab + m X), so x = X^(1/4), V1 = sqrt(2a^2 X + 2b^2), V2 = w/(V1 x^2): a point of Y_f whose Galois orbit is closed
# under tau3 only (Psi is tau1-odd, so tau1-symmetric orbits give Psi = 0). Global identity over K = Q(i, X^(1/4), V1):
# remainder = 8 Psi^f_c - archimedean average (c0sym evaluator, transported) = sum over p | 2 s1 s2 c_h; lindep.
# Written with Claude (an AI model), agent B1, 23 Dec 2026. Tier D.
import sys, math, cmath
from fractions import Fraction
sys.path.insert(0, '../degenerate_sym')
import geval
import cypari2
pari = cypari2.Pari(); pari.allocatemem(4*10**9); pari.set_real_precision(60)
ZV = pari('z'); NF0 = pari.nfinit(ZV**2 + 1)
def tower(X, d1):
    v1 = pari('varhigher("y1")'); v2 = pari('varhigher("y2")')
    r1 = pari.rnfequation(NF0, v1**4 - X, 1)
    P1, zexp, k1 = r1[0], pari.lift(r1[1]), int(r1[2]); th = v1 - k1*zexp        # X^(1/4)
    nf1 = pari.nfinit(P1)
    r2 = pari.rnfequation(nf1, v2**2 - d1, 1)
    P, t1exp, k2 = r2[0], pari.lift(r2[1]), int(r2[2]); sq = v2 - k2*t1exp
    f = lambda e: pari.substpol(pari.lift(pari.Mod(pari.subst(e, v1, t1exp), P)), v2, pari('x'))
    return pari.substpol(P, v2, pari('x')), f(zexp), f(th), pari.substpol(sq, v2, pari('x'))
def run(r, s, m):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
    m = Fraction(m); X = Fraction(4*(a**4 + b**4) - 4*a*b*m, 1)/(m*m - 4*a*a*b*b); w = 2*a*b + m*X
    Xp = pari(X.numerator)/X.denominator; d1 = 2*a*a*Xp + 2*b*b
    dn = X.denominator
    P, zz, th, sq = tower(pari(X.numerator*dn**3), d1*dn*dn)      # theta' = dn * X^(1/4), sqrt(d1 dn^2) = dn sqrt(d1)
    rb = pari.polredbest(P, 1); P2_, amap = rb[0], pari.lift(rb[1])
    sub = lambda e: pari.lift(pari.Mod(pari.subst(e, 'x', amap), P2_))
    P = P2_; zz, th, sq = sub(zz), sub(th)/dn, sub(sq)/dn
    K = pari.nfinit(P); n = int(pari.poldegree(P))
    Mo = lambda e: pari.Mod(e, P)
    I = Mo(zz); x1 = Mo(th); V1 = Mo(sq); wp = pari(w.numerator)/w.denominator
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
    arch = {'1': 0.0, 'i': 0.0}
    for xr in roots:
        ic = ev(zz, xr); xa = ev(th, xr); v1 = ev(sq, xr); v2 = complex(float(w))/(v1*xa*xa)
        # transport conjugated by the embedding: sigma(zeta8) = zeta8 if sigma(i) = i, else conj(zeta8); c' = sigma(i) sigma(c)
        up = abs(ic - 1j) < 1e-9; assert up or abs(ic + 1j) < 1e-9
        for sgz in (1, -1):              # the two places of K(zeta8) above this one (zeta8 -> +-zeta8; sqrt2 -> +-sqrt2)
            z8s = sgz*(z8 if up else z8.conjugate())
            t = xa/z8s
            u1 = sgz*v1/(math.sqrt(2)*abs(b)); u2 = sgz*v2/(math.sqrt(2)*abs(b))
            sh1 = u1/cmath.sqrt(1 - rho*rho*t**4); sh2 = u2/cmath.sqrt(1 - rho*rho/t**4)
            assert abs(abs(sh1) - 1) < 1e-8 and abs(sh1.imag) < 1e-6 and abs(abs(sh2) - 1) < 1e-8 and abs(sh2.imag) < 1e-6, (sh1, sh2)
            sh1 = round(sh1.real); sh2 = round(sh2.real)
            gi = R.g(t, 1j, sh1, sh2); g1 = R.g(t, 1, sh1, sh2)
            arch['1'] += (-gi if up else gi)/(2*n)      # c = 1: c' = sigma(c)/sigma(i) = -+i
            arch['i'] += g1/(2*n)                       # c = i: c' = 1
    rem = {c: psi[c] - arch[c] for c in psi}
    primes = sorted(set(int(p) for v in (s1*s2, N) for p in pari.factor(v)[0]) | {2})
    ident = {c: str(pari.lindep([pari(rem[c])] + [pari.log(p) for p in primes])) for c in rem}
    hR1 = float(pari.ellheight(EK, R1)/nrm); hR2 = float(pari.ellheight(EK, R2)/nrm)
    return dict(hR=(hR1, hR2), X=str(X), v2X1=None, n=n, psi=psi, arch=arch, rem=rem, ident=ident, primes=primes)
if __name__ == '__main__':
    r, s = int(sys.argv[1]), int(sys.argv[2])
    for m in sys.argv[3:]:
        o = run(r, s, m)
        print(f'{r}+{s}i m = {m}: X = {o["X"]} hR1, hR2 = {o["hR"]} deg {o["n"]} 8Psi = {o["psi"]} arch = {o["arch"]}', flush=True)
        for c in ('1', 'i'):
            print(f'    c = {c}: remainder {o["rem"][c]:+.12f}  lindep(rem, log p, p in {o["primes"]}) = {o["ident"][c]}', flush=True)
