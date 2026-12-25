# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# p = 2 values of g at points of Y_f whose conic coordinate X = x^4 lies in Q(i) (not Q): tests g_2^(1) near the
# irrational centre c (X = 3 + 2i mod 4) and the c = i part (Psi_i is not forced to 0 when i lies in the field of the point).
# Adapted from B1's p2probe3.py (same global identity, same transport conventions). Written with Claude (an AI model),
# agent p2proof, 23 Dec 2026. Tier D.
import sys, math, cmath, json
from fractions import Fraction as Fr
sys.path.insert(0, '../../degenerate_sym')
import geval
import cypari2
pari = cypari2.Pari(); pari.allocatemem(4*10**9); pari.set_real_precision(60)
ZV = pari('z'); NF0 = pari.nfinit(ZV**2 + 1)
class GI:   # Gaussian rational p + q i with Fractions
    def __init__(s, p, q=0): s.p, s.q = Fr(p), Fr(q)
    def __add__(s, o): o = o if isinstance(o, GI) else GI(o); return GI(s.p + o.p, s.q + o.q)
    __radd__ = __add__
    def __sub__(s, o): o = o if isinstance(o, GI) else GI(o); return GI(s.p - o.p, s.q - o.q)
    def __rsub__(s, o): return GI(o) - s
    def __mul__(s, o): o = o if isinstance(o, GI) else GI(o); return GI(s.p*o.p - s.q*o.q, s.p*o.q + s.q*o.p)
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = o if isinstance(o, GI) else GI(o); n = o.p*o.p + o.q*o.q
        return GI((s.p*o.p + s.q*o.q)/n, (s.q*o.p - s.p*o.q)/n)
    def pari(s): return pari(f'({s.p.numerator}/{s.p.denominator}) + ({s.q.numerator}/{s.q.denominator})*z')
    def cx(s, ic): return complex(float(s.p)) + complex(float(s.q))*ic
    def __repr__(s): return f'({s.p} + {s.q}i)'
def v2gi(g):
    """2-adic valuation of a Gaussian rational (v_2, so v_2(1+i) = 1/2)."""
    if g.p == 0 and g.q == 0: return math.inf
    return Fr(int(pari.idealval(NF0, g.pari(), pari.idealprimedec(NF0, 2)[0])), 2)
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
def point(r, s, m):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
    X = (4*(a**4 + b**4) - 4*a*b*m)/(m*m - 4*a*a*b*b); w = 2*a*b + m*X
    return X, w
def run(r, s, m):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
    X, w = point(r, s, m)
    dn = 1
    for comp in (X.p, X.q): dn = dn*comp.denominator//math.gcd(dn, comp.denominator)
    Xn = X*dn                                   # Gaussian integer
    d1 = 2*a*a*X + 2*b*b
    P, zz, th, sq = tower((Xn*(dn**3)).pari(), (d1*(dn*dn)).pari())
    rb = pari.polredbest(P, 1); P2_, amap = rb[0], pari.lift(rb[1])
    sub = lambda e: pari.lift(pari.Mod(pari.subst(e, 'x', amap), P2_))
    P = P2_; zz, th, sq = sub(zz), sub(th)/dn, sub(sq)/dn
    K = pari.nfinit(P); n = int(pari.poldegree(P))
    Mo = lambda e: pari.Mod(e, P)
    I = Mo(zz); x1 = Mo(th); V1 = Mo(sq)
    inK = lambda g: pari(g.p.numerator)/g.p.denominator + pari(g.q.numerator)/g.q.denominator*I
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
    arch = {'1': 0.0, 'i': 0.0}
    for xr in roots:
        ic = ev(zz, xr); xa = ev(th, xr); v1 = ev(sq, xr); v2 = w.cx(ic)/(v1*xa*xa)
        up = abs(ic - 1j) < 1e-9; assert up or abs(ic + 1j) < 1e-9
        for sgz in (1, -1):
            z8s = sgz*(z8 if up else z8.conjugate())
            t = xa/z8s
            u1 = sgz*v1/(math.sqrt(2)*abs(b)); u2 = sgz*v2/(math.sqrt(2)*abs(b))
            sh1 = u1/cmath.sqrt(1 - rho*rho*t**4); sh2 = u2/cmath.sqrt(1 - rho*rho/t**4)
            assert abs(abs(sh1) - 1) < 1e-8 and abs(sh1.imag) < 1e-6 and abs(abs(sh2) - 1) < 1e-8 and abs(sh2.imag) < 1e-6, (sh1, sh2)
            sh1 = round(sh1.real); sh2 = round(sh2.real)
            gi = R.g(t, 1j, sh1, sh2); g1 = R.g(t, 1, sh1, sh2)
            arch['1'] += (-gi if up else gi)/(2*n)
            arch['i'] += g1/(2*n)
    rem = {c: psi[c] - arch[c] for c in psi}
    primes = sorted(set(int(p) for v in (s1*s2, N) for p in pari.factor(v)[0]) | {2})
    ident = {}
    for c in rem:
        L = pari.lindep([pari(rem[c])] + [pari.log(p) for p in primes])
        L = [int(t) for t in L]
        ident[c] = dict(raw=L, coeff={p: (str(Fr(-L[j+1], L[0])) if L[0] else None) for j, p in enumerate(primes)},
                        resid=float(rem[c] + sum(L[j+1]*math.log(p) for j, p in enumerate(primes))/L[0]) if L[0] else None)
    return dict(r=r, s=s, m=repr(m), X=repr(X), n=n, psi=psi, arch=arch, rem=rem, ident=ident, primes=primes)
def predict(r, s, X):
    """Lemma P2-5 formula: |g_2^(1)| = 2 min(v - 1, max(0, v2(X - c) + v - 2 - v2(X - beta2))) (x log 2), c = i part 0.
    v2(X - c) for X in Q(i): X = 3 + 2i mod 4 -> >= 2 (cap); else computed from v2(X - 1) and v2(X + 1)
    using v2(c - 1) = 3/2, v2(c + 1) = 1, v2(c - (3 + 2i)) >= 2."""
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
    v = 3 + int(pari.valuation(r*s, 2))
    beta2 = GI(-Fr(a*a, b*b))
    t1 = v2gi(X - GI(3, 2))
    vXc = min(t1, Fr(2)) if t1 >= 2 else t1   # v2(X - c): if v2(X - (3+2i)) < 2 then it equals v2(X - (3+2i))
    vb = v2gi(X - beta2)
    val = 2*min(Fr(v - 1), max(Fr(0), vXc + v - 2 - vb))
    return dict(v=v, v2Xc=str(vXc), v2Xb2=str(vb), v2Xp1=str(v2gi(X + 1)), pred_abs_g2=str(val))
if __name__ == '__main__':
    r, s = int(sys.argv[1]), int(sys.argv[2])
    for ms in sys.argv[3:]:
        pq = ms.split(',')
        m = GI(Fr(pq[0]), Fr(pq[1]) if len(pq) > 1 else 0)
        X, w = point(r, s, m)
        pr = predict(r, s, X)
        o = run(r, s, m); o['pred'] = pr
        print(json.dumps(o), flush=True)
