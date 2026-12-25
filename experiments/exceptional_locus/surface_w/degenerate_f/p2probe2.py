# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# p = 2 contribution of the f-side function at points of Y_f over x1 = zeta8 * t0 (t0 rational, so t = x1/zeta8 = t0 is a
# rational point of the transported curve, at chosen 2-adic depth), by the global identity:
# remainder = 8 Psi^f_c(y) (PARI heights over K = Q(zeta8, sqrt d1, sqrt d2)) - average over the embeddings of the transported
# archimedean value (c0sym evaluator); remainder identified by lindep in log 2 and log p, p | s1 s2 c_h.
# Written with Claude (an AI model), agent B1, 23 Dec 2026. Tier D.
import sys, math, cmath
sys.path.insert(0, '../degenerate_sym')
import geval
import cypari2
pari = cypari2.Pari(); pari.allocatemem(4*10**9); pari.set_real_precision(50)
ZV = pari('z'); NF0 = pari.nfinit(ZV**4 + 1)
def tower(d1, d2):
    """K = Q(zeta8)(sqrt d1, sqrt d2), d1, d2 polynomials in z; returns P (variable y2), z, sqrt d1, sqrt d2 as polys."""
    v1 = pari('varhigher("y1")'); v2 = pari('varhigher("y2")')
    r1 = pari.rnfequation(NF0, v1**2 - d1, 1)
    P1, zexp, k1 = r1[0], pari.lift(r1[1]), int(r1[2])
    sq1 = v1 - k1*zexp
    nf1 = pari.nfinit(P1)
    d2b = pari.lift(pari.Mod(pari.subst(d2, 'z', zexp), P1))
    r2 = pari.rnfequation(nf1, v2**2 - d2b, 1)
    P, t1exp, k2 = r2[0], pari.lift(r2[1]), int(r2[2])
    sq2 = v2 - k2*t1exp
    ZZ = pari.lift(pari.Mod(pari.subst(zexp, v1, t1exp), P))
    SQ1 = pari.lift(pari.Mod(pari.subst(sq1, v1, t1exp), P))
    P = pari.substpol(P, v2, pari('x')); ZZ = pari.substpol(ZZ, v2, pari('x')) if pari.poldegree(ZZ) > 0 else ZZ
    SQ1 = pari.substpol(SQ1, v2, pari('x')); SQ2 = pari.substpol(sq2, v2, pari('x'))
    return P, ZZ, SQ1, SQ2
def run(r, s, x1expr):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
    X1 = pari.lift(pari.Mod(pari(x1expr), ZV**4 + 1))
    X14 = pari.lift(pari.Mod(X1**4, ZV**4 + 1))
    d1 = 2*a*a*X14 + 2*b*b; d2 = 2*a*a + 2*b*b*X14        # sqrt(2a^2/x1^4 + 2b^2) = sqrt(d2)/x1^2
    P, zz, y1, y2s = tower(d1, d2)
    rb = pari.polredbest(P, 1); P2_, amap = rb[0], pari.lift(rb[1])
    sub = lambda e: pari.lift(pari.Mod(pari.subst(e, 'x', amap), P2_))
    P = P2_; zz = sub(zz); y1 = sub(y1)
    X1K = pari.lift(pari.Mod(pari.subst(X1, 'z', zz), P))
    y2 = pari.lift(pari.Mod(sub(y2s)/X1K**2, P))
    K = pari.nfinit(P); n = int(pari.poldegree(P))
    M = lambda e: pari.Mod(e, P)
    Z = M(zz); I = Z**2; V1 = M(y1); V2 = M(y2)
    x1 = M(X1K); x2 = 1/x1
    assert pari.lift(V1**2 - (2*a*a*x1**4 + 2*b*b)) == 0 and pari.lift(V2**2 - (2*a*a*x2**4 + 2*b*b)) == 0 and pari.lift(Z**4 + 1) == 0
    A = 2*a*a; B = 4*A; C = 6*A; D = 4*A; q = 2*N
    a1 = pari(D)/q; a2 = C - pari(D)**2/(4*q*q); a3 = 2*q*B; b2 = a1*a1 + 4*a2
    a4 = -4*q*q*A; b4 = 2*a4 + a1*a3; c4 = b2*b2 - 24*b4
    ES = pari.ellinit([0, 0, 0, -27*c4, 0]); EK = pari.ellinit([0, 0, 0, -27*c4, 0], K)
    def fwd(x, V):
        u = x - 1
        X = (2*q*(V + q) + D*u)/u**2
        Y = (4*q*q*(V + q) + 2*q*(D*u + C*u**2) - pari(D)**2*u**2/(2*q))/u**3
        return [36*X + 3*b2, 108*(2*Y + a1*X + a3)]
    kap = list(pari.elladd(ES, fwd(pari(-1), pari(2*N)), fwd(pari(-1), pari(-2*N))))
    R1 = fwd(x1, V1); R2 = fwd(x2, V2)
    assert pari.ellisoncurve(EK, R1) and pari.ellisoncurve(EK, R2)
    def mulI(P_): return P_ if len(P_) == 1 else [-P_[0], I*P_[1]]
    def add(P_, Q_): return list(pari.elladd(EK, P_, Q_))
    def neg(P_): return P_ if len(P_) == 1 else [P_[0], -P_[1]]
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
    # archimedean average
    rho = a/abs(b); R = geval.Rho(rho); z8 = cmath.exp(1j*math.pi/4)
    roots = [complex(x) for x in pari.polroots(P)]
    ev = lambda pol, x: complex(pari.subst(pol, 'x', x))
    arch = {'1': 0.0, 'i': 0.0}
    for x in roots:
        zc = ev(zz, x); v1 = ev(y1, x); v2 = ev(y2, x); ic = zc**2
        xa = ev(X1K, x); t = xa/z8
        u1 = v1/(math.sqrt(2)*abs(b)); u2 = v2/(math.sqrt(2)*abs(b))
        sh1 = u1/cmath.sqrt(1 - rho*rho*t**4); sh2 = u2/cmath.sqrt(1 - rho*rho/t**4)
        assert abs(abs(sh1.real) - 1) < 1e-8 and abs(sh1.imag) < 1e-8 and abs(abs(sh2.real) - 1) < 1e-8, (sh1, sh2)
        sh1 = round(sh1.real); sh2 = round(sh2.real)
        arch['1'] += R.g(t, 1j, sh1, sh2)/n
        cc = 1j*ic
        gval = R.g(t, 1j, sh1, sh2) if abs(cc - 1j) < 1e-9 else (-R.g(t, 1j, sh1, sh2) if abs(cc + 1j) < 1e-9 else
               (R.g(t, 1, sh1, sh2) if abs(cc - 1) < 1e-9 else -R.g(t, 1, sh1, sh2)))
        arch['i'] += gval/n
    rem = {c: psi[c] - arch[c] for c in psi}
    primes = sorted(set(int(p) for v in (s1*s2, N) for p in pari.factor(v)[0]) | {2})
    ident = {}
    for c in rem:
        vec = [pari(rem[c])] + [pari.log(p) for p in primes]
        rel = pari.lindep(vec)
        ident[c] = (str(rel), primes)
    return dict(n=n, psi=psi, arch=arch, rem=rem, ident=ident)
if __name__ == '__main__':
    r, s = int(sys.argv[1]), int(sys.argv[2])
    for t0 in sys.argv[3:]:
        o = run(r, s, t0)
        print(f'{r}+{s}i x1 = {t0}: deg {o["n"]}, 8Psi = {o["psi"]}, arch avg = {o["arch"]}', flush=True)
        for c in ('1', 'i'):
            print(f'    c = {c}: remainder {o["rem"][c]:+.10f}; lindep [rem, log p for p in {o["ident"][c][1]}] = {o["ident"][c][0]}', flush=True)
