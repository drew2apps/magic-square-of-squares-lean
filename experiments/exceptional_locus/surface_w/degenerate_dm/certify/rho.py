# Written with Claude (an AI model). Tier D.
# Task 4 (uniformity): g_oo^(c) depends only on rho = s2/s1 (scaling_check.log). FibRho builds the same objects as
# fibre.build/cert.Fib for s1 = 1, s2 = rho with rho a real BALL (e0 = 1, ab = 1 - rho^2 > 0 for rho < 1), so that
# every enclosure of cert.Fib.eval_cf holds simultaneously for all rho in the ball.
# Release 0.9.2 (R092): the fibre in the variable rho = s2/s1, for certification on rho-intervals. Supports the LEDGER
# row "Theorem 108 and Theorem 108-rho" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, math
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
import cert
from cert import Fib, Fail, acb, arb, PI, TAU, finite, PREC


class FibRho(Fib):
    def __init__(self, rlo, rhi):
        rho = arb((rlo + rhi)/2, (rhi - rlo)/2*(1 + 1e-12))
        self.rho = rho; self.rlo, self.rhi = rlo, rhi
        one = arb(1)
        self.s1, self.s2 = 1.0, (rlo + rhi)/2          # floats: only used for skip geometry in the driver
        ab = one - rho*rho
        ap = -rho*rho
        q = acb(ab.sqrt())
        Bc, C, D = 4*ap, 6*ap, 4*ap
        a1 = D/q; a2 = C - D*D/(4*q*q); a3 = 2*q*Bc; a4 = -4*q*q*ap; a6 = a2*a4
        b2 = a1*a1 + 4*a2
        r_ = -b2/12; s_ = -a1/2; t_ = -(a3 + r_*a1)/2
        # Silverman's table for [u, r, s, t] = [1, r, s, t]
        A = a4 - s_*a3 + 2*r_*a2 - (t_ + r_*s_)*a1 + 3*r_*r_ - 2*s_*t_
        a6p = a6 + r_*a4 + r_*r_*a2 + r_*r_*r_ - t_*a3 - t_*t_ - r_*t_*a1
        self.a6p = a6p
        self.q = acb(q); self.C = acb(C); self.D = acb(D)
        self.chg = [acb(1), acb(r_), acb(s_), acb(t_)]
        self.A = acb(A)
        g2, g3 = TAU.elliptic_invariants()
        self.g2 = g2
        w4 = -g2/(4*self.A)
        if w4.real < 0:
            self.om = ((-w4).log()/4).exp()*acb(arb(1)/arb(2).sqrt(), arb(1)/arb(2).sqrt())   # e^{i pi/4}^4 = -1
        else:
            self.om = (w4.log()/4).exp()
        self.om2 = self.om*self.om; self.om3 = self.om2*self.om
        kXW, kYW = -a2, a1*a2 - a3
        kX = acb(kXW - r_); kY = acb(kYW - s_*(kXW - r_) - t_)
        self.ukap = self.elog_XY(kX, kY)
        self.e0a = acb(1); self.s1a = acb(1); self.s2a = acb(rho)
        self.ab_a = acb(ab); self.M_a = acb(rho); self.ch_a = acb(one + rho*rho)
        self.ab = 1 - self.s2**2; self.e0 = 1

    def elog_XY(self, X, Y):
        """Krawczyk with a radius adapted to the width of X (balls in rho)."""
        Xh = self.om2*X
        Yh = 2*self.om3*Y
        Xm = acb(Xh.real.mid(), Xh.imag.mid())
        u0 = Xm.elliptic_inv_p(TAU)
        if not finite(u0): raise Fail('inv_p')
        m = acb(u0.real.mid(), u0.imag.mid())
        fm = m.elliptic_p(TAU) - Xh
        dm = self.wp_d(m)
        if not (finite(fm) and finite(dm)): raise Fail('kraw eval')
        dmlo = abs(dm).lower()
        if not (dmlo > 0): raise Fail('kraw dm')
        rad = (4*abs(fm).upper()/dmlo).upper() + arb(2)**(-PREC//2)
        U = acb(arb(m.real, rad), arb(m.imag, rad))
        dU = self.wp_d(U)
        if not finite(dU): raise Fail('kraw dU')
        K = m - fm/dm + (1 - dU/dm)*(U - m)
        if not ((K.real - m.real).abs_upper() < rad and (K.imag - m.imag).abs_upper() < rad):
            raise Fail('krawczyk')
        plus = dU - Yh; minus = dU + Yh
        plus_has0 = (plus.real.contains(0) and plus.imag.contains(0))
        minus_has0 = (minus.real.contains(0) and minus.imag.contains(0))
        if plus_has0 and not minus_has0:
            return U
        if minus_has0 and not plus_has0:
            return -U
        raise Fail('sign')


if __name__ == '__main__':
    # consistency: FibRho at a thin ball around rho = 3/4 (2+i has s1 = 3, s2 = 4: rho = 4/3 > 1; use 4/3 -> swap?)
    # 4+1i: s1 = 15, s2 = 8, rho = 8/15
    F = FibRho(8/15 - 1e-25, 8/15 + 1e-25)
    print('a6 after change (should be 0):', F.a6p)
    G = Fib(4, 1)
    for t in [0.31 + 0.22j, -0.6 + 0.45j, 0.05 - 0.9j]:
        a = F.eval_cf(('T', None), t, 0.0); b = G.eval_cf(('T', None), t, 0.0)
        print(t, {c: (float(abs(a[c]).mid()) if False else abs(float(a[c].mid())), abs(float(b[c].mid()))) for c in a})
    F2 = FibRho(8/15 - 1e-3, 8/15 + 1e-3)
    for t in [0.31 + 0.22j]:
        for h in [1/64, 1/256]:
            try:
                a = F2.eval_cf(('T', None), t, h)
                print('rho +- 1e-3, h', h, {c: (round(float(a[c].mid()), 4), round(2*float(a[c].rad()), 4)) for c in a})
            except Fail as e:
                print('fail', e)
