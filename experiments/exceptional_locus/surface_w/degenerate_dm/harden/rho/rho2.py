# Written with Claude (an AI model). Tier D. push4_harden step C.
# Rho-uniform certification of sup|g_oo^(c)| with the COMBINED rho-derivative per term (push3_certify sec. 5 fix).
# Builds on (imports, read-only) next/push3/certify/{cert,driver,rho_fixed,rho_cert}.py.
#
# For rho in I = [rlo, rhi] (s1 = 1, s2 = rho, fixed curve V^2 = 1 - X^4), each u_tau at the box centre is enclosed as
#     u_tau(p_c, rho) in u_tau(p_c, rho_mid) + (rho - rho_mid) * D_tau(p_c, I),
#     D_tau = a1 dR(R1) + c a2 dR(R2) - (1 + c) dR(O_rho),   dR(P) = -(1/2)(dcx x_P + cx dx_P/drho)/(cv v_P om_ref),
# (mean-value form in rho of the analytic function rho -> u_tau(p_c, rho); dR(P) = d u_ref(P(rho))/d rho, see
# rho_fixed.FibFixedBall.du; u_j = u_ref(R_j) - u_ref(O_rho), u_kap = u_kap_ref - 2 u_ref(O_rho)), instead of enclosing
# u1, u2, u_kap separately (whose O(w) radii do not cancel where u_tau = O(|t - t0|^2)). Everything else (box
# derivative in p, log|F_c|, discs, charts) is push3_certify's code unchanged.
# Release 0.9.2 (R092): the second rho-interval run (rho2_results.jsonl), with a selftest. Supports the LEDGER row
# "Theorem 108 and Theorem 108-rho" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, math, json, time
sys.dont_write_bytecode = True
sys.path.insert(0, '../../certify')
from cert import Fib, Fail, acb, arb, PI, finite, logabs, _dlam, HALF
import cert
from rho_fixed import FibFixedBall
from rho_cert import CertRho

TAUS = ((1, 1, 1), (-1, 1, -1), (-1, -1, 1), (1, -1, -1))


class FibRho2(FibFixedBall):
    def __init__(self, rlo, rhi, ref=(2, 1)):
        FibFixedBall.__init__(self, rlo, rhi, ref)
        one = arb(1)
        M = self.mid
        self.uO_mid = M._uref(acb(1), acb((one - self.rho_mid*self.rho_mid).sqrt()))
        self.ukap_mid = self.ref.ukap - 2*self.uO_mid
        self.vO = acb((one - self.rho*self.rho).sqrt())

    def dR(self, x, v, dxdrho):
        if not (abs(v).lower() > 0): raise Fail('v0 rho')
        return (-0.5)*(self.dcx*x + self.cx*dxdrho)/(self.cv*v*self.ref.om)

    def centre_tau(self, chart, pc_a, cs):
        """As FibFixedBall.centre, but returns the four u_tau per c directly (combined rho-derivative)."""
        base, br = chart
        M = self.mid
        if br is None:
            chart_m = chart; dpdrho = acb(0)
        else:
            a, b = br
            bmid = acb(b.real.mid(), b.imag.mid())
            unit = acb(round(float(bmid.real)/abs(complex(bmid))), round(float(bmid.imag)/abs(complex(bmid))))
            chart_m = (base, (a, acb(self.rho_mid.sqrt())*unit))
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
        u1m = M._uref(x1m, v1m) - self.uO_mid
        u2m = M._uref(x2m, v2m) - self.uO_mid
        ukm = self.ukap_mid
        d1 = d2 = None
        if br is not None:
            # the vanishing coordinate has x = 1/p, v = sigma Shat_a / p^2 and dx/drho = -(b/(2 rho))/p^2, so
            # dcx x + cx dx/drho = cx sigma^2/(2 rho p^2) (dcx = cx/(2 rho)) and dR = -cx sigma/(4 rho cv Shat_a om_ref):
            # analytic through sigma = 0 (the branch point is fixed in the reference model).
            a = br[0]
            assert (base == 'T' and a == 2) or (base == 'S' and a == 1)
            dRa = -self.cx*pc_a/(4*acb(self.rho)*self.cv*Shc[a-1]*self.ref.om)
            if a == 1: d1 = dRa
            else: d2 = dRa
        if d1 is None: d1 = self.dR(x1, v1, dx1)
        if d2 is None: d2 = self.dR(x2, v2, dx2)
        dO = self.dR(acb(1), self.vO, acb(0))
        dr = acb(self.drho)
        UT = {}
        for c in cs:
            cc = acb(1) if c == '1' else acb(0, 1)
            for (chi, a1, a2) in TAUS:
                A1 = u1m if a1 == 1 else ukm - u1m
                A2 = u2m if a2 == 1 else ukm - u2m
                D = a1*d1 + cc*(a2*d2) - (1 + cc)*dO
                UT[(c, a1, a2)] = A1 + cc*A2 + dr*D
        return p_c, qc, Shc, S_c, UT


def eval_cf2(self, chart, pc, h, cs=('1', 'i')):
    """cert.eval_cf with the per-term centre values of centre_tau (rest identical)."""
    base, br = chart
    pc_a = acb(pc.real, pc.imag)
    pB = acb(arb(pc.real, h), arb(pc.imag, h))
    dp = pB - pc_a
    p_c, qc, Shc, S_c, UT = self.centre_tau(chart, pc_a, cs)
    p_B, qB, facB = self.local(chart, pB)
    ShB = []; SB = []; dShB = []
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
        dShB.append(dq[j]/(2*sh))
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
    Wc = S_c[0]*S_c[1]/self.e0a
    out = {}
    for c in cs:
        cc = acb(1) if c == '1' else acb(0, 1)
        g0 = arb(0); G = acb(0)
        for chi, a1, a2 in TAUS:
            uc = UT[(c, a1, a2)]
            Dt = (a1*d1 + cc*(a2*d2))/self.om
            l = self.lam(uc)
            dl = _dlam(uc + dp*Dt, Dt)
            if chi == 1:
                g0 = g0 + l; G = G + dl
            else:
                g0 = g0 - l; G = G - dl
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
        if c == '1':
            EpE = (4/(p_B - 1) + 4/(p_B + 1))*dpdprm
        else:
            EpE = (2/(p_B - 1) + 2/(p_B + 1) + 2/(p_B - acb(0, 1)) + 2/(p_B + acb(0, 1)))*dpdprm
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
        out[c] = g0 + 2*(dp*G).real
    return out


FibRho2.eval_cf = eval_cf2


class CertRho2(CertRho):
    def __init__(self, rlo, rhi, tol=0.5, hmin=1.0/1024):
        CertRho.__init__(self, rlo, rhi, tol, hmin)
        self.F = FibRho2(rlo, rhi)


def selftest(seed=5, intervals=((0.5, 0.504), (0.49, 0.51), (0.3, 0.32), (0.7, 0.705)), near=True):
    import random
    rnd = random.Random(seed); miss = 0; n = 0; fails = 0
    G = Fib(4, 1); F = FibRho2(8/15, 8/15)
    worst = 0
    for t in [0.31 + 0.22j, -0.6 + 0.45j, 0.05 - 0.9j, 0.93 + 0.05j]:
        for base in ('T', 'S'):
            a = F.eval_cf((base, None), t, 0.0); b = G.eval_cf((base, None), t, 0.0)
            for c in a: worst = max(worst, abs(abs(float(a[c].mid())) - abs(float(b[c].mid()))))
    print('thin FibRho2(8/15) vs Fib(4,1): max | |g| - |g| | =', worst, flush=True)
    for (lo, hi) in intervals:
        W = FibRho2(lo, hi)
        pts = [complex(rnd.uniform(-0.8, 0.8), rnd.uniform(-0.8, 0.8)) for _ in range(5)]
        if near:   # boxes near t0 = 1 and t0 = i (where the old version failed)
            for t0 in (1, 1j, -1):
                for d in (0.08, 0.12, 0.2):
                    ang = rnd.uniform(0, 2*math.pi)
                    pts.append(t0 + d*complex(math.cos(ang), math.sin(ang)))
        for t in pts:
            if abs(t) > 1: t = t/abs(t)*0.999
            h = 1/256
            try:
                e = W.eval_cf(('T', None), t, h)
            except Fail as ex:
                fails += 1; print('  fail', (lo, hi), t, ex); continue
            for j in range(3):
                r = rnd.uniform(lo, hi); q = complex(t.real + h*rnd.uniform(-1, 1), t.imag + h*rnd.uniform(-1, 1))
                v = FibRho2(r, r).eval_cf(('T', None), q, 0.0)
                for c in e:
                    n += 1
                    if not (e[c].overlaps(v[c]) or e[c].overlaps(-v[c])):
                        miss += 1; print('MISS', lo, hi, t, r, q, c, e[c], v[c])
        print((lo, hi), 'last widths', {c: round(2*float(x.rad()), 4) for c, x in e.items()}, flush=True)
    print('rho containment checks (T charts)', n, 'misses', miss, 'box fails', fails, flush=True)
    # branch charts: enclosure over (sigma-box, rho-ball) must contain g at (sigma, r) for thin r
    nb = 0; mb = 0
    for (lo, hi) in intervals:
        W = FibRho2(lo, hi)
        for base, a in (('T', 2), ('S', 1)):
            for unit in (1, 1j, -1, -1j):
                bb = acb(W.rho.sqrt())*acb(unit.real, unit.imag)
                for k in range(3):
                    sc = complex(rnd.uniform(-0.15, 0.15), rnd.uniform(-0.15, 0.15)) if k else complex(1e-4, -2e-4)
                    h = 1/512
                    try:
                        e = W.eval_cf((base, (a, bb)), sc, h)
                    except Fail as ex:
                        fails += 1; continue
                    for j in range(2):
                        r = rnd.uniform(lo, hi); q = complex(sc.real + h*rnd.uniform(-1, 1), sc.imag + h*rnd.uniform(-1, 1))
                        T = FibRho2(r, r); bt = acb(T.rho.sqrt())*acb(unit.real, unit.imag)
                        v = T.eval_cf((base, (a, bt)), q, 0.0)
                        for c in e:
                            nb += 1
                            if not (e[c].overlaps(v[c]) or e[c].overlaps(-v[c])):
                                mb += 1; print('MISS branch', lo, hi, base, unit, sc, r, q, c, e[c], v[c])
        print((lo, hi), 'branch last widths', {c: round(2*float(x.rad()), 4) for c, x in e.items()}, flush=True)
    print('branch-chart containment checks', nb, 'misses', mb, 'box fails', fails, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'selftest':
        selftest()
    else:
        rlo, rhi, nint = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
        out = sys.argv[4] if len(sys.argv) > 4 else 'rho2_results.jsonl'
        for j in range(nint):
            a = rlo + (rhi - rlo)*j/nint; b = rlo + (rhi - rlo)*(j + 1)/nint
            t0 = time.time()
            try:
                C = CertRho2(a, b)
                sup = C.run()
                rec = dict(rlo=a, rhi=b, sup1=sup['1'], supi=sup['i'], where1=str(C.where['1']), wherei=str(C.where['i']),
                           targets=C.targets, nbox=C.nbox, nfail=C.nfail, uncovered=len(C.uncovered),
                           uncovered_list=[str(u) for u in C.uncovered[:20]],
                           m0='cited (symbolic divisor identity, uniform in s1, s2; per-fibre certificates)',
                           discs=C.log, time=time.time() - t0)
            except Exception as e:
                rec = dict(rlo=a, rhi=b, error=repr(e), time=time.time() - t0)
            with open(out, 'a') as f: f.write(json.dumps(rec, default=str) + '\n')
            print(a, b, rec.get('sup1'), rec.get('supi'), 'uncovered', rec.get('uncovered'), rec.get('error'),
                  round(rec['time'], 1), flush=True)
