# Written with Claude (an AI model). Tier D.
# Ball-arithmetic (python-flint acb) circle test: for R = sum_j k_j Rb_j + T on S: y^2 = x^3 + A x over C
# (embedding w -> i), certify | |x_D(R)| - 1 | > 0.  Analytic model: Lambda = omega (Z + iZ), omega^4 = g2(Z+iZ)/(-4A),
# (x, y) = (wp(z)/omega^2 ... ) via wp(z; omega Lambda0) = omega^-2 wp(z/omega; Lambda0),
# wp'(z; omega Lambda0) = omega^-3 wp'(z/omega; Lambda0), and y = wp'/2.  [i] <-> z -> i z (square lattice).
# Elliptic logs of the basis points: flint elliptic_inv_p (rigorous enclosure of a preimage), sign fixed by wp'.
# Release 0.9.2 (R092): the certificates of the rank-2 enumeration. Supports the LEDGER row "Searches and censuses of
# W" (section "The surface W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run from this
# folder.
import flint
from flint import acb, arb, ctx


def to_acb(c):
    """c: PARI Gaussian rational (t_INT, t_FRAC, t_COMPLEX, or POLMOD in w) -> exact-ish acb."""
    import cypari2
    P = cypari2.Pari()
    c = P(c)
    if c.type() == 't_POLMOD': c = P.subst(P.lift(c), 'w', P('I'))
    re = P.real(c); im = P.imag(c)
    def q(x):
        x = P(x)
        return arb(int(P.numerator(x)))/arb(int(P.denominator(x)))
    return acb(q(re), q(im))

class Cert:
    def __init__(self, A, bits):
        ctx.prec = bits
        self.tau = acb(0, 1)
        g2, g3 = acb.elliptic_invariants(self.tau)
        self.A = to_acb(A)
        w4 = g2/(-4*self.A)
        self.om = w4 ** (acb(1)/4) if False else (w4.log()/4).exp()
    def wp(self, u):
        # reduce u mod Z + iZ (exact integer shifts)
        m = int(round(float(u.real.mid()))); n = int(round(float(u.imag.mid())))
        u = u - acb(m, n)
        p = u.elliptic_p(self.tau)
        dp = -(2*u).elliptic_sigma(self.tau)/u.elliptic_sigma(self.tau)**4
        return p, dp
    def point(self, u):
        p, dp = self.wp(u)
        om = self.om
        return p/om**2, dp/(2*om**3)
    def krawczyk(self, target, u0, r):
        """certified root of wp(u) = target near u0 (acb midpoint) in the disc |u - u0| <= r; returns a ball."""
        U = acb(u0.real.mid(), u0.imag.mid()) + acb(arb(0, r), arb(0, r))
        um = acb(u0.real.mid(), u0.imag.mid())
        fm = um.elliptic_p(self.tau) - target
        dm = -(2*um).elliptic_sigma(self.tau)/um.elliptic_sigma(self.tau)**4
        m = acb(dm.real.mid(), dm.imag.mid())
        FP = -(2*U).elliptic_sigma(self.tau)/U.elliptic_sigma(self.tau)**4
        K = um - fm/m + (1 - FP/m)*(U - um)
        if (K - um).abs_upper() < r: return K
        raise ValueError('Krawczyk failed')
    def zlog(self, X, Y, u0=None):
        """u = z/omega with point(u) = (X, Y) (balls), certified sign."""
        om = self.om
        if u0 is None:
            u = (X*om**2).elliptic_inv_p(self.tau)
        else:
            u = self.krawczyk(X*om**2, u0, arb(2)**(-(self.inbits - 30)))
        x1, y1 = self.point(u)
        if (y1 - Y).abs_upper() < (y1 + Y).abs_lower(): return u
        x2, y2 = self.point(-u)
        if (y2 - Y).abs_upper() < (y2 + Y).abs_lower(): return -u
        raise ValueError('sign not decided')

def certify_candidates(B, S, Rb, T, cands, bits, degen_alphas):
    """cands: list of (v, kap, al) as in run_fibre; returns counts. Degenerate alphas are skipped (they are real)."""
    import cypari2
    P = cypari2.Pari()
    from flint import acb
    C = Cert(S[3], bits + 128); C.inbits = bits - 40
    ex = lambda c: to_acb(c)
    chg = B['chg']; rr, ss, tt = ex(chg[1]), ex(chg[2]), ex(chg[3])
    q = ex(B['q']); Cc = acb(B['C']); Dc = acb(B['D'])
    SC = P.ellinit([0, 0, 0, P.subst(P.lift(P(S[3])), 'w', P('I')) if P(S[3]).type() == 't_POLMOD' else P(S[3]), 0], precision=bits)
    emb = lambda c: P.subst(P.lift(P(c)), 'w', P('I')) if P(c).type() == 't_POLMOD' else P(c)
    uR = []
    for j in range(2):
        zp = P.ellpointtoz(SC, [emb(Rb[j][0]), emb(Rb[j][1])], precision=bits)
        sc = P(2)**(bits - 8)
        z0 = acb(arb(int(P.round(P.real(zp)*sc)))/arb(2)**(bits - 8), arb(int(P.round(P.imag(zp)*sc)))/arb(2)**(bits - 8))
        uR.append(C.zlog(ex(Rb[j][0]), ex(Rb[j][1]), z0/C.om))
    # torsion: O -> 0, others: half periods matched by x
    halves = [acb(0.5), acb(0, 0.5), acb(0.5, 0.5)]
    uT = []
    for t in T:
        if len(t) == 1: uT.append(acb(0)); continue
        xt = ex(t[0]); hit = None
        for h in halves:
            xh, _ = C.point(h)
            if (xh - xt).abs_upper() < 1e-20: hit = h
        assert hit is not None
        uT.append(hit)
    n_cert = 0; n_unc = 0; n_skip = 0; minlow = None
    for (v, kap, al) in cands:
        ks = []
        for j in range(2):
            ks.append((int(P.real(kap[j])), int(P.imag(kap[j]))))
        for it in range(len(T)):
            if (str(al), it) in degen_alphas: n_skip += 1; continue
            u = uT[it]
            for j in range(2):
                u = u + ks[j][0]*uR[j] + ks[j][1]*(acb(0, 1)*uR[j])
            try:
                X, Y = C.point(u)
                XW = X + rr; YW = Y + ss*X + tt
                xd = 1 + (2*q*(XW + Cc) - Dc**2/(2*q))/YW
                d = abs(xd) - 1
                if d.abs_lower() > 0:
                    n_cert += 1
                    lo = float(d.abs_lower())
                    minlow = lo if minlow is None else min(minlow, lo)
                else:
                    n_unc += 1
                    if n_unc <= 2: print('CERTUNC', xd, d)
            except Exception as e:
                n_unc += 1
                if n_unc <= 2: print('CERTERR', repr(e)[:200])
    return dict(cert_excluded=n_cert, cert_undecided=n_unc, cert_skipped_degenerate=n_skip, cert_min_margin=minlow)
