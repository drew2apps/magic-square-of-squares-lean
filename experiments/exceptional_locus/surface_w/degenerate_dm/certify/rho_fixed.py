# Written with Claude (an AI model). Tier D.
# Task 4 attempt 2: rho-uniform evaluation on the FIXED curve. Over C, D_rho (s1 = 1, s2 = rho, e0 = 1) is the curve
# V^2 = 1 - X^4 (X = sqrt(rho) x); we map every point to the reference fibre 2+i (s1 = 3, s2 = 4, rho_ref = 4/3, a
# rho-independent model of the same curve) and use its lattice. u-coordinates w.r.t. the origin O_rho = (x = 1,
# v = +sqrt(1 - rho^2)) are u_ref(P) - u_ref(O_rho); kappa_rho = kappa_ref - 2 u_ref(O_rho) (sum of a fibre of x).
# rho enters only through the point coordinates, so rho can be a ball without the model-change blow-up of rho.py.
# Release 0.9.2 (R092): the rho-family at a fixed rho, with a selftest against driver.py. Supports the LEDGER row
# "Theorem 108 and Theorem 108-rho" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, math
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from cert import Fib, Fail, acb, arb, PI, TAU, finite, PREC
from rho import FibRho


class FibFixed(Fib):
    def __init__(self, rlo, rhi, ref=(2, 1), skip_O=False):
        self.ref = R = Fib(*ref)
        rho = arb((rlo + rhi)/2, (rhi - rlo)/2*(1 + 1e-12))
        self.rho = rho; self.rlo, self.rhi = rlo, rhi
        self.s1, self.s2 = 1.0, (rlo + rhi)/2
        self.rho_ref = arb(R.s2)/arb(R.s1)
        self.cx = acb((rho/self.rho_ref).sqrt())                 # x_ref = cx * x
        self.cv = acb(arb(R.e0).sqrt()*R.s1)                      # v_ref = cv * v   (needs e0_ref > 0)
        assert R.e0 > 0
        # du/dp = (dz_ref/dp)/omega_ref with dz_ref = -(1/2) dx_ref/v_ref = -(1/2) (cx/cv) dx/v  =>  omega_rho = omega_ref cv/cx
        self.om_ref = R.om
        self.om = R.om*self.cv/self.cx
        one = arb(1)
        self.e0a = acb(1); self.s1a = acb(1); self.s2a = acb(rho)
        self.ab_a = acb(one - rho*rho); self.M_a = acb(rho); self.ch_a = acb(one + rho*rho)
        self.ab = 1 - self.s2**2; self.e0 = 1
        if not skip_O:
            self.uO = self._uref(acb(1), acb((one - rho*rho).sqrt()))
            self.ukap = R.ukap - 2*self.uO

    def _uref(self, x, v):
        R = self.ref
        X, Y = R.toS(self.cx*x, self.cv*v)
        return self.elog_ref(X, Y)

    def elog_ref(self, X, Y):
        R = self.ref
        Xh = R.om2*X; Yh = 2*R.om3*Y
        Xm = acb(Xh.real.mid(), Xh.imag.mid())
        u0 = Xm.elliptic_inv_p(TAU)
        if not finite(u0): raise Fail('inv_p')
        m = acb(u0.real.mid(), u0.imag.mid())
        fm = m.elliptic_p(TAU) - Xh
        dm = R.wp_d(m)
        if not (finite(fm) and finite(dm)): raise Fail('kraw eval')
        dmlo = abs(dm).lower()
        if not (dmlo > 0): raise Fail('kraw dm')
        rad = (4*abs(fm).upper()/dmlo).upper() + arb(2)**(-PREC//2)
        U = acb(arb(m.real, rad), arb(m.imag, rad))
        dU = R.wp_d(U)
        if not finite(dU): raise Fail('kraw dU')
        K = m - fm/dm + (1 - dU/dm)*(U - m)
        if not ((K.real - m.real).abs_upper() < rad and (K.imag - m.imag).abs_upper() < rad):
            raise Fail('krawczyk')
        plus = dU - Yh; minus = dU + Yh
        p0 = plus.real.contains(0) and plus.imag.contains(0)
        m0 = minus.real.contains(0) and minus.imag.contains(0)
        if p0 and not m0: return U
        if m0 and not p0: return -U
        raise Fail('sign')

    # eval_cf calls toS(x, v) then elog_XY(X, Y): pass the (x, v) of the rho-model through
    def toS(self, x, v):
        return x, v

    def elog_XY(self, x, v):
        return self._uref(x, v) - self.uO


if __name__ == '__main__' and len(sys.argv) == 1:
    # thin ball at rho = 8/15 (fibre 4+1i: s1 = 15, s2 = 8) against Fib(4, 1)
    F = FibFixed(8/15 - 1e-25, 8/15 + 1e-25)
    G = Fib(4, 1)
    worst = 0
    for t in [0.31 + 0.22j, -0.6 + 0.45j, 0.05 - 0.9j, 0.7 - 0.1j]:
        for base in ('T', 'S'):
            a = F.eval_cf((base, None), t, 0.0); b = G.eval_cf((base, None), t, 0.0)
            for c in a:
                worst = max(worst, abs(abs(float(a[c].mid())) - abs(float(b[c].mid()))))
    print('thin ball vs Fib(4,1): max | |g| - |g| | =', worst)
    for w in [1e-4, 1e-3, 1e-2]:
        try:
            F2 = FibFixed(0.5 - w, 0.5 + w)
            print('w', w, 'uO rad', float(F2.uO.real.rad()), 'ukap rad', float(F2.ukap.real.rad()))
            for h in [1/64, 1/256]:
                try:
                    a = F2.eval_cf(('T', None), 0.31 + 0.22j, h)
                    print('   h', h, {c: (round(float(a[c].mid()), 4), round(2*float(a[c].rad()), 4)) for c in a})
                except Fail as e:
                    print('   h', h, 'fail', e)
        except Fail as e:
            print('w', w, 'fail', e)


# ---------------- rho-ball version: mean-value form in rho for the centre values ----------------
class FibFixedBall(FibFixed):
    """rho in [rlo, rhi] as a ball. Centre values: u(P(rho)) = u(P(rho_mid)) + (rho - rho_mid) * du/drho(ball),
    du/drho = -(1/2) (d x_ref/drho) / (v_ref omega_ref) along the path rho' in [rho_mid, rho] (v continuous, != 0)."""
    def __init__(self, rlo, rhi, ref=(2, 1)):
        rm = (rlo + rhi)/2
        self.mid = FibFixed(rm, rm, ref)
        self.ref_shared = self.mid.ref          # exact midpoint (radius 0 up to the 1e-12 inflation of 0)
        self.rho_mid = arb(rm)
        FibFixed.__init__(self, rlo, rhi, ref, skip_O=True)
        self.drho = self.rho - self.rho_mid       # ball [-w, w]
        one = arb(1)
        self.dcx = acb(1/(2*(self.rho*self.rho_ref).sqrt()))
        # O_rho = (1, sqrt(1 - rho^2)) by the mean-value form
        vO = acb((one - self.rho*self.rho).sqrt())
        self.uO = self.mid._uref(acb(1), acb((one - self.rho_mid*self.rho_mid).sqrt())) + self.du(acb(1), vO, acb(0))
        self.ukap = self.ref.ukap - 2*self.uO

    def du(self, x, v, dxdrho):
        """(rho - rho_mid) * du/drho, with x, v, dx/drho balls over the rho-interval."""
        dxref = self.dcx*x + self.cx*dxdrho
        if not (abs(v).lower() > 0): raise Fail('v0 rho')
        return acb(self.drho)*(-0.5)*dxref/(self.cv*v*self.ref.om)

    def centre(self, chart, pc_a):
        base, br = chart
        M = self.mid
        if br is None:
            chart_m = chart
            dpdrho = acb(0)
        else:
            a, b = br
            bm = b.mid() if hasattr(b, 'mid') else b
            bmid = acb(b.real.mid(), b.imag.mid())
            unit = acb(round(float(bmid.real)/abs(complex(bmid))), round(float(bmid.imag)/abs(complex(bmid))))
            b_mid = acb(self.rho_mid.sqrt())*unit
            chart_m = (base, (a, b_mid))
            dpdrho = b/(2*acb(self.rho))
        p_m, q_m, fac_m = M.local(chart_m, pc_a)
        Sh_m = [q_m[j].sqrt() for j in range(2)]
        S_m = [fac_m[j]*Sh_m[j] for j in range(2)]
        p_c, qc, facc = self.local(chart, pc_a)
        Shc = []
        for j in range(2):
            ratio = qc[j]/q_m[j]
            if not (finite(ratio) and ratio.real > 0): raise Fail('ratio rho')
            Shc.append(Sh_m[j]*(ratio.log()/2).exp())
        S_c = [facc[j]*Shc[j] for j in range(2)]
        def pts(p, S):
            if base == 'T':
                return (p, S[0]), (1/p, S[1]/(p*p))
            return (1/p, S[0]/(p*p)), (p, S[1])
        (x1m, v1m), (x2m, v2m) = pts(p_m, S_m)
        (x1, v1), (x2, v2) = pts(p_c, S_c)
        if base == 'T':
            dx1, dx2 = dpdrho, -dpdrho/(p_c*p_c)
        else:
            dx1, dx2 = -dpdrho/(p_c*p_c), dpdrho
        u1c = M._uref(x1m, v1m) + self.du(x1, v1, dx1) - self.uO
        u2c = M._uref(x2m, v2m) + self.du(x2, v2, dx2) - self.uO
        return p_c, qc, Shc, S_c, u1c, u2c


def selftest():
    import random
    G = Fib(4, 1)
    F = FibFixedBall(8/15, 8/15)
    worst = 0
    for t in [0.31 + 0.22j, -0.6 + 0.45j, 0.05 - 0.9j]:
        for base in ('T', 'S'):
            a = F.eval_cf((base, None), t, 0.0); b = G.eval_cf((base, None), t, 0.0)
            for c in a: worst = max(worst, abs(abs(float(a[c].mid())) - abs(float(b[c].mid()))))
    print('FibFixedBall thin vs Fib(4,1):', worst)
    # containment in rho: enclosure for rho-ball must contain the thin values at sampled rho (up to sign)
    rnd = random.Random(3); miss = 0; n = 0
    for (lo, hi) in [(0.49, 0.51), (0.3, 0.32), (0.7, 0.705)]:
        W = FibFixedBall(lo, hi)
        for k in range(6):
            t = complex(rnd.uniform(-0.8, 0.8), rnd.uniform(-0.8, 0.8)); h = 1/128
            try:
                e = W.eval_cf(('T', None), t, h)
            except Fail as ex:
                print('fail', ex); continue
            for j in range(3):
                r = rnd.uniform(lo, hi); q = complex(t.real + h*rnd.uniform(-1, 1), t.imag + h*rnd.uniform(-1, 1))
                v = FibFixedBall(r, r).eval_cf(('T', None), q, 0.0)
                for c in e:
                    n += 1
                    if not (e[c].overlaps(v[c]) or e[c].overlaps(-v[c])): miss += 1; print('MISS', lo, hi, t, r, q, c, e[c], v[c])
        print((lo, hi), 'widths', {c: round(2*float(x.rad()), 3) for c, x in e.items()})
    print('rho containment checks', n, 'misses', miss)


if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'ball':
    selftest()
