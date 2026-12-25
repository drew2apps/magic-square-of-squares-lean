# Written with Claude (an AI model). Tier D. c0sym: the explicit bound of Lemma LR (rho near 1), via Lemma R_r on |t| = r.
# arb ball arithmetic (python-flint); every bound is the upper (or lower) end of its ball.
import sys, math
sys.path.insert(0, '.')
from flint import arb
import flint
flint.ctx.prec = 128
import smallrho as S
PI, OM0, LOG2, VARPI = S.PI, S.OM0, S.LOG2, S.VARPI
Q4 = VARPI/4                                    # varpi/4 = |t+ - om0/2| coordinates, see the write-up


def Aser(x, K=40):
    """A(x) = int_0^x dX/sqrt(1-X^4) for real 0 <= x < 1 (ball): sum_{k<K} + tail, 0 <= tail <= x^{4K+1}/((4K+1)(1-x^4)).
    [c0sym_fix MUST-3: the tail now starts at k = K; the original started at k = K+1.]"""
    x = arb(x)
    s = arb(0); c = arb(1)
    for k in range(K):
        s += c*x**(4*k + 1)/(4*k + 1)
        c = c*(2*k + 1)/(2*k + 2)
    return s + arb(0, 1)*(x**(4*K + 1)/((4*K + 1)*(1 - x**4)))


def C_glob():
    """lambda(z) <= -2 log d(z, Lambda) + C_glob for all z."""
    return 2*(PI/2).log() + PI/2 + 4*S.qsum_neglog1m(PI.exp())


def bounds(rho, r):
    rho = arb(rho); r = arb(r)
    sr = rho.sqrt()
    x1 = sr*r; y1 = r/sr                         # |X1| = sqrt(rho) r, |Y| = r/sqrt(rho)
    assert y1 < 0.75
    Ax, Ay = Aser(x1), Aser(y1)
    Dab = (Ay - Ax)/2                             # >= |alpha - beta|/2
    Sab = (Ay + Ax)/2                             # >= |alpha +- beta|/2, |alpha +- i beta|/2
    u = 1 - sr
    da_lo = u.sqrt()
    da_up = 2*u.sqrt()/((1 + sr)*(1 + rho)).sqrt()
    Cg = C_glob(); lmin = S.lam_min_lb(); KW = arb(3)/2*LOG2 - lmin
    r2 = rho*rho; r4 = r**4
    wmax = r*r*((1 + r2*r4)*(1 + r2/r4)).sqrt()
    out = {}
    # ---- c = i ----
    d1 = da_lo/arb(2).sqrt() - Dab               # distance of z(+,+), z(-,-) from Lambda
    assert d1 > 0
    s1 = (da_up/arb(2).sqrt() + Dab)/OM0
    lam_small = -2*d1.log() + S.E_up(s1)
    dB = OM0/arb(2).sqrt() - Sab - da_up/arb(2).sqrt()   # distance of z(+,-), z(-,+) (near t0)
    assert dB > 0
    lam_t0 = -2*dB.log() + Cg
    # refinement (translation by T0): lambda(t0 + delta) <= log 2 + E_up(|delta|/om0) - log(1 - eps_wp(|delta|/om0))
    sd = (Sab + da_up/arb(2).sqrt())/OM0
    if sd < 0.45 and S.eps_wp(sd) < 1:
        lam_t0 = lam_t0.min(LOG2 + S.E_up(sd) - (1 - S.eps_wp(sd)).log())
    Nmax_i = wmax + (1 - r2)*r*r
    F_i = (2*lam_small).max(2*lam_t0) + Nmax_i.log()
    sO = da_up/(arb(2).sqrt()*OM0)
    lt0_lo = lmin.max(LOG2 - S.E_dn(sO) - (1 + S.eps_wp(sO)).log())     # lambda(t0 - (1+i) da/2) >= this
    sig_i = 2*lt0_lo + 2*(-2*(da_up/arb(2).sqrt()).log() - S.E_dn(sO)) + 2*rho.log()
    B_i = 2*F_i - sig_i + 8*KW + 4*(1/r).log()
    # ---- c = 1 ----  centres t+ - da, t+ + t0 - da at distance sqrt((varpi/4 - da)^2 + (varpi/4)^2) from Lambda
    assert da_up < Q4
    dc = ((Q4 - da_up)**2 + Q4**2).sqrt() - Sab
    assert dc > 0
    lam_e = -2*dc.log() + Cg
    # refinement (translation by T+-, |e| = 2): lambda(h + delta) <= (3/2) log 2 + E_up - log(1 - eps_wp - 2|delta|^2)
    dl = da_up + Sab; sd = dl/OM0
    if sd < 0.45:
        den = 1 - S.eps_wp(sd) - 2*dl*dl
        if den > 0:
            lam_e = lam_e.min(arb(3)/2*LOG2 + S.E_up(sd) - den.log())
    P1max = ((1 + r2)**2*r*r + 2*r2*(1 + r4))/(1 - r2)
    F_1 = 2*lam_e + (wmax + P1max).log()
    sa = da_up/OM0
    le_lo = lmin.max(arb(3)/2*LOG2 - S.E_dn(sa) - (1 + S.eps_wp(sa) + 2*da_up*da_up).log())   # lambda(t-+ - da) >= this
    sig_1 = 4*le_lo + 2*(rho*(1 + r2)/(1 - r2)).log()
    B_1 = 2*F_1 - sig_1 + 8*KW + 4*(1/r).log()
    out['i'] = B_i; out['1'] = B_1
    out['aux'] = {'d1': float(d1.lower()), 'dB': float(dB.lower()), 'dc': float(dc.lower()), 'da_lo': float(da_lo.lower()),
                  'da_up': float(da_up.upper()), 'Dab': float(Dab.upper()), 'Sab': float(Sab.upper())}
    return out


def thr_hi(rho, T):
    """X-threshold with L >= log max(25, (1 + rho^2)/(1 - rho)^2)."""
    rho = arb(rho)
    ch = ((1 + rho*rho)/((1 - rho)**2)).max(arb(25))
    k = 2*arb(T)*arb(2).sqrt()
    return (k - 2)*ch.log() - k*LOG2


if __name__ == '__main__':
    if sys.argv[1] == 'cert':
        lo, hi, n, r = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
        for T in (arb(5)/2, arb(145)/2):
            worst = None
            for j in range(n):
                # balls in u = -log(1 - rho), uniform
                ua = -math.log(1 - lo) + (-math.log(1 - hi) + math.log(1 - lo))*j/n
                ub = -math.log(1 - lo) + (-math.log(1 - hi) + math.log(1 - lo))*(j + 1)/n
                a, b = 1 - math.exp(-ua), 1 - math.exp(-ub)
                rho = arb((a + b)/2, (b - a)/2*(1 + 1e-9))
                bd = bounds(rho, r)
                for c in ('1', 'i'):
                    m = float((thr_hi(rho, T) - bd[c]).lower())
                    if worst is None or m < worst[0]: worst = (m, a, b, c)
            print('r=%g T=%s: min margin over [%g, %g] (%d balls): %s' % (r, T, lo, hi, n, worst))
    else:
        r = float(sys.argv[1])
        for a in sys.argv[2:]:
            rho = float(a); b = bounds(rho, r)
            print(rho, 'B_1 <= %.4f  B_i <= %.4f  thr_K1 = %.4f  thr_K8 = %.2f' % (float(b['1'].upper()), float(b['i'].upper()),
                  float(thr_hi(rho, arb(5)/2).lower()), float(thr_hi(rho, arb(145)/2).lower())), b['aux'])
