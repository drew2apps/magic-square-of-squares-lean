# Written with Claude (an AI model). Tier D.
# Certified upper bound for sup over Y(C) of |g_oo^(c)|, c in {1, i}, on one fibre (subdivision + ball arithmetic).
#
# Cover of P^1_t (|g| depends on t only, see cert.py):
#   chart T  (p = t,   |p| <= 1),  chart S (p = 1/t, |p| <= 1), quadtree boxes, each evaluated by Fib.eval_box;
#   branch discs D(b, rhoB) in each chart (the 4 branch points with |b| = rho_b < 1), parametrised by p = b + sig^2;
#   max-principle discs Delta = D_T(t0, rhoD), t0 in {1, -1, i, -i} (the only points where single terms are
#   singular): sup_Delta |g| <= max_{dDelta} |g| + 2 sup_Delta |P_a|, sup |P_a| <= 4 pi (rhoD L)^2,
#   L >= sup_Delta |u_tau'|; plus the rigorous check that g has no log term at t0 (inner circle of radius rhoD/K:
#   |m| log K <= M_out + M_in + 2 sup|P_a| forces m = 0 when log K is larger).
# Release 0.9.2 (R092): the certified sup of |g_oo| on one rank-1 fibre (python3 -I -B driver.py r s margin), with the
# test C0* < (5/2) h(G). Supports the LEDGER row "Theorem 108 and Theorem 108-rho" (section "The surface W", tier D);
# README: experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, math, time, json
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from cert import Fib, Fail, acb, arb, PI

EPS_COVER = 1e-13


def box_minabs(cx, cy, h, zx=0.0, zy=0.0):
    dx = max(abs(cx - zx) - h, 0.0); dy = max(abs(cy - zy) - h, 0.0)
    return math.hypot(dx, dy)


def box_maxabs(cx, cy, h, zx=0.0, zy=0.0):
    return math.hypot(abs(cx - zx) + h, abs(cy - zy) + h)


class Certifier:
    def __init__(self, r, s, targets, tol=0.02, hmin=1e-7, verbose=False):
        self.F = F = Fib(r, s)
        self.tol = tol; self.hmin = hmin; self.verbose = verbose
        self.targets = targets      # acceptance thresholds only (a box is accepted when its certified upper bound
                                    # for |g| is below the threshold, or when its enclosure is narrower than tol)
        s1, s2 = F.s1, F.s2
        self.rhob = math.sqrt(min(s1, s2)/max(s1, s2))
        delta = 1 - self.rhob                     # distance from the branch points to the singular points (and
        self.delta = delta                        # from the singular points to the outer branch points: 1/rhob - 1 > delta)
        self.rhoD = min(delta/3, 0.2)
        self.rhoB = min(delta/3, 0.25*self.rhob)
        rb = arb(min(s1, s2))/arb(max(s1, s2))
        rb = rb.sqrt()
        self.bs = [acb(rb), acb(0, rb), acb(-rb), acb(0, -rb)]
        self.bsf = [complex(self.rhob, 0), complex(0, self.rhob), complex(-self.rhob, 0), complex(0, -self.rhob)]
        # which S_a vanishes at the inner branch points: chart T: a = 1 if s1 < s2 else 2; chart S: a = 1 if s2 < s1
        self.aT = 1 if s1 < s2 else 2
        self.aS = 1 if s2 < s1 else 2
        self.t0s = [1+0j, -1+0j, 1j, -1j]
        self.sup = {'1': 0.0, 'i': 0.0}
        self.where = {'1': None, 'i': None}
        self.nbox = 0; self.nfail = 0; self.uncovered = []
        self.log = []
        self.hist = {}

    def record(self, vals, tag):
        for c, v in vals.items():
            ub = float(v.abs_upper())
            if ub > self.sup[c]:
                self.sup[c] = ub; self.where[c] = tag

    def width_ok(self, vals, tol=None):
        tol = self.tol if tol is None else tol
        return all(float(v.rad()) * 2 <= tol or float(v.abs_upper()) <= self.targets[c] for c, v in vals.items())

    # ------------- quadtree on a chart -------------
    def skip_box(self, base, cx, cy, h):
        # entirely outside the unit disc of the chart
        if box_minabs(cx, cy, h) > 1.0 + 1e-9: return True      # safety margins against float rounding
        # entirely inside a branch disc of this chart
        for b in self.bsf:
            if box_maxabs(cx, cy, h, b.real, b.imag) < self.rhoB*(1 - 1e-9) - 1e-12: return True
        # entirely inside a max-principle disc (in the t-coordinate)
        for t0 in self.t0s:
            if base == 'T':
                if box_maxabs(cx, cy, h, t0.real, t0.imag) < self.rhoD*(1 - 1e-9): return True
            else:
                s0 = 1/t0
                mn = box_minabs(cx, cy, h)
                if mn > 0 and box_maxabs(cx, cy, h, s0.real, s0.imag)/mn < self.rhoD*(1 - 1e-9): return True
        return False

    def run_tree(self, chart, root_c, root_h, skip):
        stack = [(root_c, root_h, 0)]
        while stack:
            c, h, d = stack.pop()
            if skip(c.real, c.imag, h): continue
            ok = False
            try:
                vals = self.F.eval_cf(chart, c, h)
                self.nbox += 1
                ok = self.width_ok(vals)
            except Fail as e:
                self.nfail += 1
                vals = None
            if ok:
                self.record(vals, (chart, c, h))
                self.hist[d] = self.hist.get(d, 0) + 1
                continue
            if h < self.hmin:
                if vals is not None:
                    self.record(vals, (chart, c, h)); continue
                self.uncovered.append((chart, c, h)); continue
            h2 = h/2 + EPS_COVER
            for sx in (-1, 1):
                for sy in (-1, 1):
                    stack.append((complex(c.real + sx*h/2, c.imag + sy*h/2), h2, d + 1))

    def charts(self, ngrid=16):
        off = complex(1e-3*math.sqrt(2), 1e-3*math.sqrt(3))
        H = 1.0 + 2e-3
        for base in ('T', 'S'):
            # root square [off +- H]^2 split into ngrid x ngrid squares (half-side H/ngrid, slightly inflated)
            hh = H/ngrid
            for i in range(ngrid):
                for j in range(ngrid):
                    c = complex(off.real - H + (2*i + 1)*hh, off.imag - H + (2*j + 1)*hh)
                    self.run_tree((base, None), c, hh + EPS_COVER, lambda x, y, h, base=base: self.skip_box(base, x, y, h))
            a = self.aT if base == 'T' else self.aS
            rs = math.sqrt(self.rhoB)
            for k, b in enumerate(self.bs):
                offs = complex(1e-4*rs*math.sqrt(5), 1e-4*rs*math.sqrt(7))
                self.run_tree((base, (a, b)), offs, rs*(1 + 2e-4),
                              lambda x, y, h, rs=rs: box_minabs(x, y, h) > rs*(1 + 1e-9))

    # ------------- max-principle discs -------------
    def circle(self, t0, rho, narc=64, depth_max=14, tol=None):
        """max over the circle |t - t0| = rho of |g| (per c), by arcs covered by squares."""
        M = {'1': 0.0, 'i': 0.0}
        stack = [(2*math.pi*k/narc, 2*math.pi*(k+1)/narc, 0) for k in range(narc)]
        while stack:
            a0, a1, d = stack.pop()
            am = (a0 + a1)/2
            cen = complex(t0.real + rho*math.cos(am), t0.imag + rho*math.sin(am))
            h = rho*(a1 - a0)/2*1.02 + 1e-15 + 1e-13*rho
            try:
                vals = self.F.eval_cf(('T', None), cen, h)
                self.nbox += 1
                ok = self.width_ok(vals, tol)
            except Fail:
                self.nfail += 1; vals = None; ok = False
            if not ok and d < depth_max:
                stack.append((a0, am, d+1)); stack.append((am, a1, d+1)); continue
            if vals is None:
                return None
            for c, v in vals.items():
                M[c] = max(M[c], float(v.abs_upper()))
        return M

    def disc(self, t0):
        F = self.F
        rho = self.rhoD
        R = rho*(1 + 1e-9)
        # L >= sup over the square [t0 +- R]^2 of (|dz1/dt| + |dz2/dt|)/|omega| = (1/(2|S1|) + 1/(2|S2|))/|omega|,
        # by 16 x 16 sub-squares (lower bounds of |S_j^2| from the endpoint bounds of real and imaginary parts)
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
                Lm = (0.5/math.sqrt(los[0]) + 0.5/math.sqrt(los[1]))/omlo*(1 + 1e-12)
                Lmax = max(Lmax, Lm)
        L = Lmax
        pa = 4*math.pi*(rho*L)**2*1.0000001
        Mout = self.circle(t0, rho)
        if Mout is None: raise RuntimeError('outer circle failed')
        res = {}
        for c in ('1', 'i'):
            res[c] = Mout[c] + 2*pa
        # m = 0 check (inner circle)
        K = math.exp(min(max(Mout.values()) + 2*pa + 10, 80))
        for attempt in range(3):
            Min = self.circle(t0, rho/K, tol=0.5)
            if Min is None: raise RuntimeError('inner circle failed')
            okm = all(math.log(K) > Mout[c] + Min[c] + 2*pa for c in ('1', 'i'))
            if okm: break
            K = K**2
        self.log.append(dict(t0=str(t0), rho=rho, L=L, Pa=pa, Mout=Mout, Min=Min, logK=math.log(K), m0=okm))
        if not okm: raise RuntimeError('m = 0 check failed')
        for c in ('1', 'i'):
            if res[c] > self.sup[c]:
                self.sup[c] = res[c]; self.where[c] = ('disc', t0)
        return res

    def run(self):
        t = time.time()
        self.charts()
        for t0 in self.t0s:
            self.disc(t0)
        self.time = time.time() - t
        return self.sup


def default_targets(r, s, margin=1.0):
    gh = {o['tau']: o for o in json.load(open('../heights/ghat.json'))}
    s1, s2 = r*r - s*s, 2*r*s
    hG = gh[f'{r}+{s}i']['hG']
    ch = s1*s1 + s2*s2
    return {'1': abs(4*hG - 2*math.log(ch)) + margin, 'i': 2*math.log((s1 + s2)/abs(s1 - s2)) + margin}


if __name__ == '__main__':
    r, s = int(sys.argv[1]), int(sys.argv[2])
    margin = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
    C = Certifier(r, s, default_targets(r, s, margin))
    sup = C.run()
    print(f'{r}+{s}i: sup|g^(1)| <= {sup["1"]:.6f} (at {C.where["1"]}), sup|g^(i)| <= {sup["i"]:.6f} (at {C.where["i"]}); '
          f'boxes {C.nbox}, fails {C.nfail}, uncovered {len(C.uncovered)}, {C.time:.1f}s; accepted by depth {sorted(C.hist.items())}')
    for e in C.log: print('  disc', e)
