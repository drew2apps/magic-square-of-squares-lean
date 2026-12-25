# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# p = 2 value of the f-side function at the points y0 over x1 = 0 (x2 = oo) of Y_f (depth 0 for the p | b^2 - a^2 case):
# 8 Psi^f_c(y0) by PARI global heights over Q(zeta8) of Q_tau = e1 R1 + c e2 R2 + K_tau (R1 = [(0, V) - O_f],
# R2 = [oo-point - O_f]); minus the archimedean value (closed form 2 log(s1/s2) up to sign, c0sym evaluator check);
# the rest identified by lindep in log 2 and log p (p | s1 s2 c_h).  Written with Claude (an AI model), agent B1. Tier D.
import sys, math, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9); pari.set_real_precision(60)
Kp = pari('z^4+1'); K = pari.nfinit(Kp)
z = pari('Mod(z, z^4+1)'); I = z**2; S2 = z - z**3
def run(r, s):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
    A = 2*a*a; B = 4*A; C = 6*A; D = 4*A; q = 2*N
    a1 = pari(D)/q; a2 = C - pari(D)**2/(4*q*q); a3 = 2*q*B; b2 = a1*a1 + 4*a2
    a4 = -4*q*q*A; b4 = 2*a4 + a1*a3; c4 = b2*b2 - 24*b4
    ES = pari.ellinit([0, 0, 0, -27*c4, 0]); EK = pari.ellinit([0, 0, 0, -27*c4, 0], K)
    def toS(X, Y): return [36*X + 3*b2, 108*(2*Y + a1*X + a3)]
    def fwd(x, V):
        u = x - 1
        return toS((2*q*(V + q) + D*u)/u**2, (4*q*q*(V + q) + 2*q*(D*u + C*u**2) - pari(D)**2*u**2/(2*q))/u**3)
    def finf(eps):   # limit x -> oo on the sheet V ~ eps*sqrt(A) x^2, sqrt(A) = sqrt2 * a
        return toS(2*q*eps*S2*a, pari(0))
    # sanity of the limit: compare with a large rational x numerically
    xx = pari(10)**12; Vn = pari.sqrt(2*a*a*xx**4 + 2*b*b)
    Pn = fwd(xx, Vn); Pi = [pari.subst(pari.lift(c), 'z', pari.exp(pari('Pi*I/4'))) for c in finf(1)]
    # (z -> exp(i pi/4) makes S2 -> +sqrt2)
    err = max(abs(complex(Pn[0]) - complex(Pi[0])), abs(complex(Pn[1]) - complex(Pi[1])))/abs(complex(Pi[0]))
    kap = list(pari.elladd(ES, fwd(I**2*pari(1), pari(2*N)) if False else fwd(pari(-1), pari(2*N)), fwd(pari(-1), pari(-2*N))))
    def mulI(P): return P if len(P) == 1 else [-P[0], I*P[1]]
    def add(P, Q): return list(pari.elladd(EK, P, Q))
    def neg(P): return P if len(P) == 1 else [P[0], -P[1]]
    out = {}
    for e1s in (1, -1):
        for e2s in (1, -1):
            R1 = fwd(pari(0), e1s*S2*b); R2 = finf(e2s)
            assert pari.ellisoncurve(EK, R1) and pari.ellisoncurve(EK, R2)
            vals = {}
            for cname in ('1', 'i'):
                tot = pari(0)
                for e1, e2, chi in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)):
                    P = R1 if e1 == 1 else neg(R1)
                    Q2 = R2 if e2 == 1 else neg(R2)
                    if cname == 'i': Q2 = mulI(Q2)
                    Kt = [0]
                    if e1 == -1: Kt = add(Kt, kap)
                    if e2 == -1: Kt = add(Kt, kap if cname == '1' else mulI(kap))
                    Qt = add(add(P, Q2), Kt)
                    h = pari(0) if len(Qt) == 1 else pari.ellheight(EK, Qt)
                    tot += chi*h
                vals[cname] = tot
            out[(e1s, e2s)] = vals
    # normalisation: PARI's nf height of a rational point vs its Q height
    GQ = fwd(pari(-1), pari(2*N)); nrm = pari.ellheight(EK, GQ)/pari.ellheight(ES, GQ)
    return dict(s1=s1, s2=s2, a=a, b=b, N=N, err=err, nrm=float(nrm), vals={k: {c: float(v/nrm) for c, v in w.items()} for k, w in out.items()})
if __name__ == '__main__':
    for arg in sys.argv[1:]:
        r, s = map(int, arg.split('+'))
        o = run(r, s)
        s1, s2 = o['s1'], o['s2']
        so = lambda n: n // (2**((n & -n).bit_length() - 1))
        lg = 2*abs(math.log(s1/s2))
        print(arg, 's1, s2 =', s1, s2, 'limit check %.1e' % o['err'], 'nf height factor', o['nrm'])
        for k, w in o['vals'].items():
            psi1, psii = w['1'], w['i']
            # candidates: 8Psi_1 - (+-)2|log(s1/s2)|, in units of log 2 after removing odd parts +-2 log s1 -+ 2 log so(s2)
            outs = []
            for sa in (1, -1):
                rem = psi1 - sa*lg
                for so_ in (1, -1):
                    rem2 = rem - so_*2*(math.log(s1) - math.log(so(s2)))
                    outs.append('arch %+d odd %+d: %+.6f log2' % (sa, so_, rem2/math.log(2)))
            print('   sheets', k, '8Psi_1 = %+.8f, 8Psi_i = %+.8f' % (psi1, psii), '|', '; '.join(outs))
