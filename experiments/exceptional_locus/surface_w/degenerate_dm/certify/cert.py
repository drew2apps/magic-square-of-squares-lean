# Written with Claude (an AI model). Tier D.
# Certified (ball-arithmetic) enclosures of the archimedean local term g_oo^(c) of heights.md (E0, D3) on Y(C).
#
#   g(y) = sum_tau chi(tau) lam(Q_tau(y)) + log|F_c(y)|,   Q_tau = R1^tau + c R2^tau,  chi = (+1,-1,-1,+1)
#   lam(Q) = 2 [ -log|theta1(u, i)| + pi Im(u)^2 ]  (+ a constant that cancels since sum chi = 0),
#   u = elog(Q)/omega, Lambda = omega Z[i] the period lattice of S: y^2 = x^3 + A x (x = wp, y = wp'/2).
#
# Elliptic logarithms of R1, R2 are never followed globally: |g| is invariant under the deck group of Y -> P^1_t
# (g is odd under tau1, tau2, even under tau3), so every box may use its own sheet. On a box B with reference point
# p_c, z_j(p) = z_j(p_c) + (p - p_c) * mean of dz_j/dp on [p_c, p] (mean value form; dz_j/dp is an explicit algebraic
# function, dz = -(1/2) dx/v, kappa0_check.py), z_j(p_c) by a Krawczyk-verified elliptic logarithm.
# Release 0.9.2 (R092): ball-arithmetic (python-flint arb/acb) enclosures of the archimedean term g_oo on a fibre:
# charts, centred forms, boxes. Supports the LEDGER row "Theorem 108 and Theorem 108-rho" (section "The surface W",
# tier D); README: experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, math, time
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from fibre import build, qi_to_acb, P
from flint import acb, arb, ctx

PREC = 128
ctx.prec = PREC
TAU = acb(0, 1)
PI = arb.pi()
HALF = arb(1)/2


class Fail(Exception):
    pass


QN = [(-PI*arb(2*n + 1)*arb(2*n + 1)/4).exp() for n in range(12)]     # q^((n+1/2)^2), q = e^{-pi} (tau = i)
NTH = 7
_E = (-PI*(arb(2*NTH + 1)*arb(2*NTH + 1)/4 - (2*NTH + 1))).exp()
TAIL0 = 4*_E
TAIL1 = 2*PI*2*(2*NTH + 3)*_E


def theta1(u):
    """theta1(u, i) = 2 sum_{n>=0} (-1)^n q^{(n+1/2)^2} sin((2n+1) pi u), for |Im u| <= 1 (checked); terms n <= 9,
    tail bounded by 2 sum_{n>=10} e^{-pi (n+1/2)^2} e^{(2n+1) pi |Im u|} <= 4 e^{-pi 110.25 + 21 pi} (geometric)."""
    ymax = u.imag.abs_upper()
    if not (ymax < 1): raise Fail('theta range')
    tot = acb(0)
    piu = PI*u
    for n in range(NTH):
        t = QN[n]*((2*n + 1)*piu).sin()
        tot = tot + t if n % 2 == 0 else tot - t
    # tail: 2 sum_{n>=N} e^{-pi(n+1/2)^2} e^{(2n+1) pi |Im u|} <= 4 e^{-pi((N+1/2)^2 - (2N+1))} (ratio <= e^{-2 pi N})
    tail = TAIL0
    return 2*tot + acb(arb(0, tail), arb(0, tail))


def finite(x):
    return x.is_finite()


def logabs(z):
    """enclosure of log|z| over the ball z, from the endpoint bounds of |Re z| and |Im z| (avoids the loss of
    midpoint-radius squaring). Raises Fail if the ball may contain 0."""
    if not finite(z): raise Fail('logabs nonfinite')
    l1, u1 = z.real.abs_lower(), z.real.abs_upper()
    l2, u2 = z.imag.abs_lower(), z.imag.abs_upper()
    lo = (l1*l1 + l2*l2).lower(); hi = (u1*u1 + u2*u2).upper()
    if not (lo > 0): raise Fail('logabs0')
    iv = arb((lo + hi)/2, (hi - lo)/2)
    return iv.log()/2


class Fib:
    def __init__(self, r, s):
        B = build(r, s)
        self.r, self.s = r, s
        self.s1, self.s2, self.ab, self.e0 = B['s1'], B['s2'], B['ab'], B['e0']
        self.M = self.s1*self.s2; self.ch = self.s1**2 + self.s2**2
        self.q = qi_to_acb(B['q']); self.C = acb(B['C']); self.D = acb(B['D'])
        self.chg = [qi_to_acb(c) for c in B['chg']]
        assert self.chg[0] == acb(1)
        self.A = qi_to_acb(B['A'])
        g2, g3 = TAU.elliptic_invariants()
        self.g2 = g2
        # omega^4 = -g2(Z[i]) / (4 A)
        w4 = -g2/(4*self.A)
        self.om = (w4.log()/4).exp()
        self.om2 = self.om**2; self.om3 = self.om**3
        kX, kY = qi_to_acb(B['kap'][0]), qi_to_acb(B['kap'][1])
        self.ukap = self.elog_XY(kX, kY)
        e0, s1, s2 = acb(self.e0), acb(self.s1), acb(self.s2)
        self.e0a, self.s1a, self.s2a = e0, s1, s2
        self.ch_a = acb(self.ch); self.M_a = acb(self.M); self.ab_a = acb(self.ab)

    # ---------------- curve maps -----------------
    def toS(self, x, v):
        """(x, v) on D (v^2 = e0 s1^2 - e0 s2^2 x^4) -> (X, Y) on S, as in heights/ginf.py Fib.toS."""
        u = x - 1
        q, C, D = self.q, self.C, self.D
        XW = (2*q*(v + q) + D*u)/(u*u)
        YW = (4*q*q*(v + q) + 2*q*(D*u + C*u*u) - D*D*u*u/(2*q))/(u*u*u)
        _, rr, ss, tt = self.chg
        X = XW - rr
        Y = YW - ss*(XW - rr) - tt
        return X, Y

    @staticmethod
    def wp_d(u):
        """wp'(u; Z + iZ) = -sigma(2u)/sigma(u)^4."""
        sg = u.elliptic_sigma(TAU); sg2 = sg*sg
        return -(2*u).elliptic_sigma(TAU)/(sg2*sg2)

    def elog_XY(self, X, Y):
        """u = z/omega with wp(z) = X, wp'(z) = 2Y, as a rigorous ball (Krawczyk + sign check). Raises Fail."""
        Xh = self.om2*X
        Yh = 2*self.om3*Y
        u0 = Xh.elliptic_inv_p(TAU)
        if not finite(u0): raise Fail('inv_p')
        m = acb(u0.real.mid(), u0.imag.mid())
        rad = arb(2)**(-PREC//2)
        U = acb(arb(m.real, rad), arb(m.imag, rad))
        fm = m.elliptic_p(TAU) - Xh
        dm = self.wp_d(m)
        dU = self.wp_d(U)
        if not (finite(fm) and finite(dm) and finite(dU)): raise Fail('kraw eval')
        # Krawczyk: K = m - fm/dm + (1 - dU/dm)(U - m) must lie in the interior of U
        K = m - fm/dm + (1 - dU/dm)*(U - m)
        if not ((K.real - m.real).abs_upper() < rad and (K.imag - m.imag).abs_upper() < rad):
            raise Fail('krawczyk')
        # sign: the zero u* in U has wp'(u*) = +-Yh; wp'(u*) in dU
        plus = dU - Yh; minus = dU + Yh
        plus_has0 = (plus.real.contains(0) and plus.imag.contains(0))
        minus_has0 = (minus.real.contains(0) and minus.imag.contains(0))
        if plus_has0 and not minus_has0:
            return U
        if minus_has0 and not plus_has0:
            return -U
        raise Fail('sign')

    @staticmethod
    def lam(u):
        # reduce mod Z[i] (lam is exactly Z[i]-periodic), then theta1 by its series with an explicit tail bound
        n1 = round(float(u.real.mid())); n2 = round(float(u.imag.mid()))
        u = u - acb(n1, n2)
        th = theta1(u)
        y = u.imag
        return 2*(-logabs(th) + PI*(y*y))

    # ---------------- charts -----------------
    # chart = (base, br) with base in {'T', 'S'}; br = None or (a, b) with a in {1, 2} the S_a that vanishes at b.
    def Ssq(self, base, p):
        e0, s1, s2 = self.e0a, self.s1a, self.s2a
        p2 = p*p; p4 = p2*p2
        if base == 'T':
            return e0*(s1*s1 - s2*s2*p4), e0*(s1*s1*p4 - s2*s2)
        else:
            return e0*(s1*s1*p4 - s2*s2), e0*(s1*s1 - s2*s2*p4)

    def lead(self, base, a):
        e0, s1, s2 = self.e0a, self.s1a, self.s2a
        if base == 'T':
            return -e0*s2*s2 if a == 1 else e0*s1*s1
        else:
            return e0*s1*s1 if a == 1 else -e0*s2*s2

    def Pc(self, p, c):
        p2 = p*p
        if c == '1':
            return (self.ch_a*self.ch_a*p2 - 2*self.M_a*self.M_a*(1 + p2*p2))/self.ab_a
        return self.ab_a*p2

    def local(self, chart, prm):
        """Return (p, [Ssq-like quantities for S1, S2], factor info) as functions of the chart parameter."""
        base, br = chart
        if br is None:
            p = prm
            q1, q2 = self.Ssq(base, p)
            return p, (q1, q2), (acb(1), acb(1))      # S_j = sqrt(q_j) * fac_j
        a, b = br
        sig = prm
        p = b + sig*sig
        qq = list(self.Ssq(base, p))
        Q = ((p + b)*p + b*b)*p + b*b*b
        qq[a-1] = self.lead(base, a)*Q
        fac = [acb(1), acb(1)]; fac[a-1] = sig
        return p, tuple(qq), tuple(fac)

    def eval_box(self, chart, pc, h, cs=('1', 'i')):
        """Enclosure of g^(c) on the square box |Re(prm-pc)|, |Im(prm-pc)| <= h. pc: complex (python) center.
        Returns dict c -> arb, or raises Fail."""
        base, br = chart
        pc_a = acb(pc.real, pc.imag)       # exact (python floats are dyadic)
        hb = arb(0, h)
        pB = acb(arb(pc.real, h), arb(pc.imag, h))
        # center quantities
        p_c, qc, facc = self.local(chart, pc_a)
        Sc = []
        for j in range(2):
            sq = qc[j].sqrt()
            Sc.append(sq)
        # box quantities, branch tracked from the center: sqrt(q(B)) = sqrt(q(c)) * sqrt(q(B)/q(c))
        p_B, qB, facB = self.local(chart, pB)
        SB = []; ShB = []
        for j in range(2):
            ratio = qB[j]/qc[j]
            if not finite(ratio) or not (ratio.real > 0): raise Fail('ratio')
            sh = Sc[j]*(ratio.log()/2).exp()
            ShB.append(sh)
            SB.append(facB[j]*sh)
        Shc = Sc
        S_c = [facc[j]*Shc[j] for j in range(2)]
        # derivatives dz_j/dprm on the box
        sgn = 1 if base == 'T' else -1
        if br is None:
            d1 = -sgn*HALF/SB[0]; d2 = sgn*HALF/SB[1]
        else:
            a, b = br
            sigB = pB
            # dz/dp = -sgn/(2 S1) resp. +sgn/(2 S2); dp/dsig = 2 sig; S_a = sig * Shat_a
            if a == 1:
                d1 = -sgn/ShB[0]                       # = -sgn/(2 sig Shat) * 2 sig
                d2 = sgn*sigB/SB[1]
            else:
                d1 = -sgn*sigB/SB[0]
                d2 = sgn/ShB[1]
        if not (finite(d1) and finite(d2)): raise Fail('dz')
        # points R1, R2 at the center
        if base == 'T':
            x1, x2 = p_c, 1/p_c
            v1, v2 = S_c[0], S_c[1]/(p_c*p_c)
        else:
            x1, x2 = 1/p_c, p_c
            v1, v2 = S_c[0]/(p_c*p_c), S_c[1]
        X1, Y1 = self.toS(x1, v1); X2, Y2 = self.toS(x2, v2)
        u1c = self.elog_XY(X1, Y1); u2c = self.elog_XY(X2, Y2)
        dp = pB - pc_a
        uk = self.ukap
        Wv = SB[0]*SB[1]/self.e0a
        out = {}
        for c in cs:
            cc = acb(1) if c == '1' else acb(0, 1)
            tot = arb(0)
            for chi, a1, a2 in ((1, 1, 1), (-1, 1, -1), (-1, -1, 1), (1, -1, -1)):
                uc = (u1c if a1 == 1 else uk - u1c) + cc*(u2c if a2 == 1 else uk - u2c)
                Dt = (a1*d1 + cc*(a2*d2))/self.om       # derivative of this u_tau on the box (one ball)
                l = self.lam(uc + dp*Dt)
                tot = tot + l if chi == 1 else tot - l
            # log|F_c| = log|kap_c| + log|E_c(p)| - 2 log|W + Pc|  (= -(...) with W - Pc), from
            # (W - Pc)(W + Pc) = kap_c E_c(p): c = 1: kap = -(M ch/ab)^2, E = (p^2-1)^4; c = i: kap = -M^2, E = (p^4-1)^2
            Pv = self.Pc(p_B, c)
            num = Wv - Pv; den = Wv + Pv
            if c == '1':
                logk = 2*(abs(self.M_a*self.ch_a/self.ab_a)).log()
                logE = 4*(abs(p_B - 1).log() + abs(p_B + 1).log())
            else:
                logk = 2*abs(self.M_a).log()
                logE = 2*(abs(p_B - 1).log() + abs(p_B + 1).log() + abs(p_B - acb(0, 1)).log() + abs(p_B + acb(0, 1)).log())
            try:
                if abs(den).lower() >= abs(num).lower():
                    lf = logk + logE - 2*logabs(den)
                else:
                    lf = 2*logabs(num) - logk - logE
            except Fail:
                raise Fail('Fc')
            if not finite(lf): raise Fail('Fc2')
            out[c] = tot + lf
        return out


if __name__ == '__main__':
    F = Fib(2, 1)
    print('omega', F.om, 'ukap', F.ukap)
    t0 = time.time()
    for pc in [0.3 + 0.2j, -0.55 + 0.4j, 0.1 - 0.7j]:
        print(pc, {k: v.str(5, radius=True) for k, v in F.eval_box(('T', None), pc, 1e-30).items()})
    print('time', time.time() - t0)


# ---------------------------------------------------------------------------------------------------------------
# Centered (mean-value) form: g(B) in g(p_c) + 2 Re((B - p_c) * G(B)), G = d g / d p (Wirtinger derivative),
#   d lam(u(p))/dp = -u'(p) [theta1'(u)/theta1(u) + 2 pi i Im u],   d log|F_c|/dp = (W'Pc - W Pc')/(kap_c E_c).
# ---------------------------------------------------------------------------------------------------------------
def theta1_d(u):
    """theta1'(u, i) = 2 pi sum (-1)^n (2n+1) q^{(n+1/2)^2} cos((2n+1) pi u), |Im u| < 1; tail as in theta1 (x 2 pi 21 x 2)."""
    ymax = u.imag.abs_upper()
    if not (ymax < 1): raise Fail('theta range')
    tot = acb(0)
    piu = PI*u
    for n in range(NTH):
        t = QN[n]*(2*n + 1)*((2*n + 1)*piu).cos()
        tot = tot + t if n % 2 == 0 else tot - t
    # tail of 2 pi sum (2n+1) ...: <= 2 pi * 2 (2N+3) e^{-pi((N+1/2)^2 - (2N+1))}
    tail = TAIL1
    return 2*PI*tot + acb(arb(0, tail), arb(0, tail))


def _dlam(u, du):
    n1 = round(float(u.real.mid())); n2 = round(float(u.imag.mid()))
    u = u - acb(n1, n2)
    th = theta1(u)
    if not (abs(th).lower() > 0):
        l1, l2 = th.real.abs_lower(), th.imag.abs_lower()
        if not ((l1*l1 + l2*l2).lower() > 0): raise Fail('theta0d')
    return -du*(theta1_d(u)/th + 2*PI*acb(0, 1)*u.imag)


def eval_cf(self, chart, pc, h, cs=('1', 'i')):
    base, br = chart
    pc_a = acb(pc.real, pc.imag)
    pB = acb(arb(pc.real, h), arb(pc.imag, h))
    dp = pB - pc_a
    # ---- center: exact point evaluation (hook: subclasses may override Fib.centre) ----
    p_c, qc, Shc, S_c, u1c, u2c = self.centre(chart, pc_a)
    uk = self.ukap
    Wc = S_c[0]*S_c[1]/self.e0a
    # ---- box ----
    p_B, qB, facB = self.local(chart, pB)
    ShB = []; SB = []; dShB = []
    # dq_j/dprm on the box
    sgn = 1 if base == 'T' else -1
    e0, s1, s2 = self.e0a, self.s1a, self.s2a
    p2B = p_B*p_B; p3B = p2B*p_B
    if br is None:
        dpdprm = acb(1)
    else:
        a, b = br
        dpdprm = 2*pB
    if base == 'T':
        dq = [-4*e0*s2*s2*p3B*dpdprm, 4*e0*s1*s1*p3B*dpdprm]
    else:
        dq = [4*e0*s1*s1*p3B*dpdprm, -4*e0*s2*s2*p3B*dpdprm]
    if br is not None:
        a, b = br
        dQ = (3*p2B + 2*b*p_B + b*b)*dpdprm
        dq[a-1] = self.lead(base, a)*dQ
    for j in range(2):
        ratio = qB[j]/qc[j]
        if not finite(ratio) or not (ratio.real > 0): raise Fail('ratio')
        sh = Shc[j]*(ratio.log()/2).exp()
        ShB.append(sh); SB.append(facB[j]*sh)
        dShB.append(dq[j]/(2*sh))                  # d(Shat_j)/dprm
    # dS_j/dprm (S_j = fac_j * Shat_j, fac = sigma for the vanishing one: dfac/dsigma = 1)
    dSB = []
    for j in range(2):
        if br is not None and br[0] == j + 1:
            dSB.append(ShB[j] + pB*dShB[j])
        else:
            dSB.append(dShB[j])
    if br is None:
        d1 = -sgn*HALF/SB[0]; d2 = sgn*HALF/SB[1]
    else:
        a, b = br
        if a == 1:
            d1 = -sgn/ShB[0]; d2 = sgn*pB/SB[1]
        else:
            d1 = -sgn*pB/SB[0]; d2 = sgn/ShB[1]
    if not (finite(d1) and finite(d2)): raise Fail('dz')
    WB = SB[0]*SB[1]/self.e0a
    dWB = (dSB[0]*SB[1] + SB[0]*dSB[1])/self.e0a
    out = {}
    for c in cs:
        cc = acb(1) if c == '1' else acb(0, 1)
        g0 = arb(0); G = acb(0)
        for chi, a1, a2 in ((1, 1, 1), (-1, 1, -1), (-1, -1, 1), (1, -1, -1)):
            uc = (u1c if a1 == 1 else uk - u1c) + cc*(u2c if a2 == 1 else uk - u2c)
            Dt = (a1*d1 + cc*(a2*d2))/self.om
            l = self.lam(uc)
            dl = _dlam(uc + dp*Dt, Dt)
            if chi == 1:
                g0 = g0 + l; G = G + dl
            else:
                g0 = g0 - l; G = G - dl
        # log|F_c| at the center (factored form as in eval_box) and its derivative on the box
        if c == '1':
            kap = -(self.M_a*self.ch_a/self.ab_a)**2
            def Efun(p):
                w = (p - 1)*(p + 1); w2 = w*w; return w2*w2
            P_c = self.Pc(p_c, c); P_B = self.Pc(p_B, c)
            dP_B = (2*self.ch_a*self.ch_a*p_B - 8*self.M_a*self.M_a*p3B)/self.ab_a*dpdprm
        else:
            kap = -(self.M_a*self.M_a)
            def Efun(p):
                p2 = p*p; w = p2*p2 - 1; return w*w
            P_c = self.Pc(p_c, c); P_B = self.Pc(p_B, c)
            dP_B = 2*self.ab_a*p_B*dpdprm
        num = Wc - P_c; den = Wc + P_c
        lk = abs(kap).log(); lE = logabs(Efun(p_c))
        use_den = bool(abs(den).lower() >= abs(num).lower())
        if use_den:
            lf = lk + lE - 2*logabs(den)
        else:
            lf = 2*logabs(num) - lk - lE
        # derivative: F = kap E/(W+P)^2 = (W-P)^2/(kap E); dlog|F|/dp = (1/2)[E'/E - 2(W'+P')/(W+P)] resp.
        # (1/2)[2(W'-P')/(W-P) - E'/E]; E'/E = sum m_k/(p - r_k) (times dp/dprm)
        if c == '1':
            EpE = (4/(p_B - 1) + 4/(p_B + 1))*dpdprm
        else:
            EpE = (2/(p_B - 1) + 2/(p_B + 1) + 2/(p_B - acb(0, 1)) + 2/(p_B + acb(0, 1)))*dpdprm
        # W +- P on the box by its own mean-value form (centre value + dp * derivative on the box)
        if use_den:
            dd = (Wc + P_c) + dp*(dWB + dP_B)
            l1, l2 = dd.real.abs_lower(), dd.imag.abs_lower()
            if not ((l1*l1 + l2*l2).lower() > 0): raise Fail('Fd')
            GF = (EpE - 2*(dWB + dP_B)/dd)/2
        else:
            dd = (Wc - P_c) + dp*(dWB - dP_B)
            l1, l2 = dd.real.abs_lower(), dd.imag.abs_lower()
            if not ((l1*l1 + l2*l2).lower() > 0): raise Fail('Fd')
            GF = (2*(dWB - dP_B)/dd - EpE)/2
        G = G + GF
        g0 = g0 + lf
        if not (finite(g0) and finite(G)): raise Fail('nonfinite')
        val = g0 + 2*(dp*G).real
        out[c] = val
    return out


def centre(self, chart, pc_a):
    base, br = chart
    p_c, qc, facc = self.local(chart, pc_a)
    Shc = [qc[j].sqrt() for j in range(2)]
    S_c = [facc[j]*Shc[j] for j in range(2)]
    if base == 'T':
        x1, x2 = p_c, 1/p_c
        v1, v2 = S_c[0], S_c[1]/(p_c*p_c)
    else:
        x1, x2 = 1/p_c, p_c
        v1, v2 = S_c[0]/(p_c*p_c), S_c[1]
    X1, Y1 = self.toS(x1, v1); X2, Y2 = self.toS(x2, v2)
    u1c = self.elog_XY(X1, Y1); u2c = self.elog_XY(X2, Y2)
    return p_c, qc, Shc, S_c, u1c, u2c


Fib.eval_cf = eval_cf
Fib.centre = centre
