# Written with Claude (an AI model). Tier D. Task 4: certified sup|g_oo^(c)| uniformly for rho = s2/s1 in an interval
# (g_oo depends on tau only through rho; FibFixedBall evaluates the whole rho-interval at once).
# usage: python3 -I rho_cert.py rlo rhi nint [worker k K]  -> appends to rho_results.jsonl
# Release 0.9.2 (R092): certified sup |g_oo| uniformly for rho in an interval (Theorem 108-rho's archimedean input).
# Supports the LEDGER row "Theorem 108 and Theorem 108-rho" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, math, json, time
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from driver import Certifier, box_minabs, box_maxabs
from rho_fixed import FibFixedBall
from cert import acb, arb, Fail


class CertRho(Certifier):
    def __init__(self, rlo, rhi, tol=0.5, hmin=1.0/1024):
        self.F = F = FibFixedBall(rlo, rhi)
        self.tol = tol; self.hmin = hmin; self.verbose = False
        rm = (rlo + rhi)/2
        self.targets = {'1': 1.4, 'i': 2*math.log((1 + rhi)/(1 - rhi)) + 1.0}
        self.rhob = math.sqrt(rm)
        delta = 1 - math.sqrt(rhi)
        self.delta = delta
        self.rhoD = min(delta/3, 0.2)
        bw = (math.sqrt(rhi) - math.sqrt(rlo))/2 + 1e-12          # |b - b_mid| <= bw
        self.rhoB = min(delta/3, 0.25*math.sqrt(rlo))
        self.bw = bw
        sr = F.rho.sqrt()
        self.bs = [acb(sr), acb(0, sr), acb(-sr), acb(0, -sr)]
        self.bsf = [complex(self.rhob, 0), complex(0, self.rhob), complex(-self.rhob, 0), complex(0, -self.rhob)]
        self.aT = 2; self.aS = 1                                  # s1 = 1 > s2 = rho
        self.t0s = [1+0j, -1+0j, 1j, -1j]
        self.sup = {'1': 0.0, 'i': 0.0}; self.where = {'1': None, 'i': None}
        self.nbox = 0; self.nfail = 0; self.uncovered = []; self.log = []; self.hist = {}

    def skip_box(self, base, cx, cy, h):
        if box_minabs(cx, cy, h) > 1.0 + 1e-9: return True
        for b in self.bsf:
            # the sigma-chart covers D(b_true, rhoB) for every rho in the interval; |b_true - b_mid| <= bw
            if box_maxabs(cx, cy, h, b.real, b.imag) < (self.rhoB - self.bw)*(1 - 1e-9) - 1e-12: return True
        for t0 in self.t0s:
            if base == 'T':
                if box_maxabs(cx, cy, h, t0.real, t0.imag) < self.rhoD*(1 - 1e-9): return True
            else:
                s0 = 1/t0
                mn = box_minabs(cx, cy, h)
                if mn > 0 and box_maxabs(cx, cy, h, s0.real, s0.imag)/mn < self.rhoD*(1 - 1e-9): return True
        return False


    def disc(self, t0):
        """As Certifier.disc, without the inner-circle m = 0 test: with rho a ball the rho-uncertainty of u_tau
        swamps |u_tau| ~ |t - t0|^k on a tiny circle. m = 0 is taken from the per-fibre certificates (108 values of
        rho) and the constancy of the integer m in rho (it is fixed by the orders of div F_c and of Q_tau = O at t0,
        heights.md P2/C1, which do not depend on rho)."""
        F = self.F
        rho = self.rhoD
        R = rho*(1 + 1e-9)
        nsub = 16; hs = R/nsub
        Lmax = 0.0
        omlo = float(abs(F.om).lower())*(1 - 1e-12)
        for i in range(nsub):
            for j in range(nsub):
                cx = t0.real - R + (2*i + 1)*hs; cy = t0.imag - R + (2*j + 1)*hs
                tB = acb(arb(cx, hs*(1 + 1e-9)), arb(cy, hs*(1 + 1e-9)))
                q1, q2 = F.Ssq('T', tB)
                los = []
                for qq in (q1, q2):
                    l1, l2 = qq.real.abs_lower(), qq.imag.abs_lower()
                    lo = float((l1*l1 + l2*l2).lower())*(1 - 1e-12)
                    if not lo > 0: raise RuntimeError('branch point near Delta')
                    los.append(lo)
                Lmax = max(Lmax, (0.5/math.sqrt(los[0]) + 0.5/math.sqrt(los[1]))/omlo*(1 + 1e-12))
        L = Lmax
        pa = 4*math.pi*(rho*L)**2*1.0000001
        Mout = self.circle(t0, rho)
        if Mout is None: raise RuntimeError('outer circle failed')
        self.log.append(dict(t0=str(t0), rho=rho, L=L, Pa=pa, Mout=Mout, m0='cited'))
        for c in ('1', 'i'):
            v = Mout[c] + 2*pa
            if v > self.sup[c]:
                self.sup[c] = v; self.where[c] = ('disc', t0)


if __name__ == '__main__':
    rlo, rhi, nint = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    k, K = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1)
    for j in range(nint):
        if j % K != k: continue
        a = rlo + (rhi - rlo)*j/nint; b = rlo + (rhi - rlo)*(j + 1)/nint
        t0 = time.time()
        try:
            C = CertRho(a, b)
            sup = C.run()
            rec = dict(rlo=a, rhi=b, sup1=sup['1'], supi=sup['i'], targets=C.targets, nbox=C.nbox, nfail=C.nfail,
                       uncovered=len(C.uncovered), m0='cited (per-fibre certificates + constancy in rho)',
                       discs=C.log, time=time.time() - t0)
        except Exception as e:
            rec = dict(rlo=a, rhi=b, error=repr(e), time=time.time() - t0)
        with open('rho_results.jsonl', 'a') as f: f.write(json.dumps(rec) + '\n')
        print(a, b, rec.get('sup1'), rec.get('supi'), rec.get('uncovered'), rec.get('error'), round(rec['time'], 1), flush=True)
