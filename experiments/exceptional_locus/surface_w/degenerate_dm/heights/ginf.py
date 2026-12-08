# Written with Claude (an AI model). Tier D. Archimedean local term g_inf(y) = sum_tau chi(tau) lambda_inf(Q_tau(y))
# + s*log|phi_c(t,w)|, on Y(C), sampled; s = +-1 chosen by boundedness near the support (degenerate pairs).
# Release 0.9.2 (R092): the archimedean local term g_inf on a fibre, sampled (the C0* estimate of heights.md).
# Supports the LEDGER row "Theorem 108 and Theorem 108-rho" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, math, random, json
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from step1_copy import *
P.set_real_precision_bits(256); P('default(realprecision, 77)'); ONE = P('1.0'); PB = 256
I = P('I')
def cx(z):
    z = P(z)
    if str(P.type(z)) == 't_POLMOD': return P.subst(P.lift(z), 'w', I)
    return z
class Fib:
    def __init__(self, r, s):
        B = build(r, s); self.B = B
        self.s1, self.s2 = B['s1'], B['s2']; self.ab = B['ab']; self.e0 = B['e0']
        self.M = self.s1*self.s2; self.ch = self.s1**2 + self.s2**2
        EW = B['EW']
        self.a = [cx(EW[j]) for j in range(5)]
        self.chg = [cx(c) for c in B['chg']]
        self.EWC = P.ellinit(self.a, precision=PB)
        self.SC = P.ellchangecurve(self.EWC, self.chg)
        self.q = cx(B['q']); self.C = B['C']; self.D = B['D']
        self.kap = P.ellchangepoint([-self.a[1], self.a[0]*self.a[1] - self.a[2]], self.chg)
        self.om = P("(E)->E.omega")(self.SC); self.et = P("(E)->E.eta")(self.SC)
    def toS(self, x, v):
        u = x - 1
        if abs(u) < 1e-40: raise ValueError
        q, C, D = self.q, self.C, self.D
        X = (2*q*(v+q) + D*u)/u**2
        Y = (4*q**2*(v+q) + 2*q*(D*u + C*u**2) - P(D)**2*u**2/(2*q))/u**3
        return P.ellchangepoint([X, Y], self.chg)
    def lam(self, R):
        if len(R) == 1: return None
        z = P.ellpointtoz(self.SC, R, precision=PB)
        w1, w2 = self.om[0], self.om[1]
        # z = a w1 + b w2 with a, b real
        M2 = P.matrix(2, 2, [P.real(w1), P.real(w2), P.imag(w1), P.imag(w2)])
        ab_ = P.matsolve(M2, P.matrix(2, 1, [P.real(z), P.imag(z)]))
        a_, b_ = ab_[0, 0], ab_[1, 0]
        etaz = a_*self.et[0] + b_*self.et[1]
        sig = P.ellsigma(self.SC, z, precision=PB)
        return float(-2*P.log(P.abs(sig), precision=PB) + P.real(z*etaz))
    def point(self, t, e1, e2):
        s1, s2, e0 = self.s1, self.s2, self.e0
        t = t*ONE
        v1 = e1*P.sqrt(e0*s1**2 - e0*s2**2*t**4)
        v2 = e2*P.sqrt(e0*s1**2 - e0*s2**2*t**(-4))
        R1 = self.toS(t, v1); R2 = self.toS(1/t, v2)
        w = v1*v2*t**2/e0
        return R1, R2, w
    def g(self, t, e1, e2, cname, sgn):
        R1, R2, w = self.point(t, e1, e2)
        S = self.SC
        def cm(R): return R if cname == '1' else ([-R[0], I*R[1]] if len(R) > 1 else R)
        kR1 = P.elladd(S, self.kap, P.ellneg(S, R1)); kR2 = P.elladd(S, self.kap, P.ellneg(S, R2))
        Qs = [(1, P.elladd(S, R1, cm(R2))), (-1, P.elladd(S, R1, cm(kR2))), (-1, P.elladd(S, kR1, cm(R2))),
              (1, P.elladd(S, kR1, cm(kR2)))]
        tot = 0.0
        for ch, Q in Qs:
            l = self.lam(Q)
            if l is None: return None
            tot += ch*l
        ab, M, chh = self.ab, self.M, self.ch
        if cname == '1':
            Pt = (chh**2*t**2 - 2*M**2*(1 + t**4))/ab
        else:
            Pt = ab*t**2
        phi = (w - Pt)/(w + Pt)
        return tot + sgn*float(P.log(P.abs(phi), precision=PB))
if __name__ == '__main__':
    r, s = int(sys.argv[1]), int(sys.argv[2])
    F = Fib(r, s)
    # boundedness test near the support: t -> 1, -1, i, -i, all sheets, both signs of log|phi|
    for cname in ['1', 'i']:
        for sgn in [1, -1]:
            worst = 0.0
            for t0 in [P(1), P(-1), I, -I]:
                for eps in [P('1/1000'), P('1/1000000'), P('1/1000000000')]:
                    for e1 in [1, -1]:
                        for e2 in [1, -1]:
                            val = F.g(t0*(1 + eps*(1 + P('3/10')*I)), e1, e2, cname, sgn)
                            worst = max(worst, abs(val))
            print(f'{r}+{s}i c={cname} sign {sgn:+d}: max |g| near support = {worst:.4f}', flush=True)
