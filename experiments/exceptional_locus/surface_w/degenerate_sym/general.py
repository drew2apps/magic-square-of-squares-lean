# Written with Claude (an AI model). Tier D. c0sym: Lemma G, the explicit bound of Lemma R_r on |t| = r for general rho
# (exact delta_a by series, direction-aware distances to the lattice). arb/acb ball arithmetic (python-flint).
import sys, math
sys.path.insert(0, '.')
from flint import arb, acb
import flint
flint.ctx.prec = 128
import smallrho as S
import largerho as L
PI, OM0, LOG2, VARPI = S.PI, S.OM0, S.LOG2, S.VARPI
I = acb(0, 1)
om0 = VARPI*(1 - I)/2                            # Z[i]-generator of Lambda (PARI's omega_2)
T0 = acb(VARPI/2)                                # z(T0)
TP = VARPI*(1 - I)/4                             # z(T+), x = 2i
TM = -VARPI*(1 + I)/4                            # z(T-), x = -2i
HALF = [(acb(0), None), (T0, ('T0', LOG2, arb(0))), (TP, ('T+', 3*LOG2/2, arb(2))), (TM, ('T-', 3*LOG2/2, arb(2)))]
CG = L.C_glob()
LMIN = S.lam_min_lb()
KW = arb(3)/2*LOG2 - LMIN


def lattice_near(p):
    """the 4 lattice points around p (componentwise floor/ceil in u = p/om0)."""
    u = p/om0
    a, b = u.real, u.imag
    fa, fb = int(math.floor(float(a.mid()))), int(math.floor(float(b.mid())))
    out = []
    for da in (-1, 0, 1, 2):
        for db in (-1, 0, 1, 2):
            out.append(om0*acb(fa + da, fb + db))
    return out


def dist_lattice(p):
    """lower bound (arb) for dist(p, Lambda); p an acb ball."""
    best = None
    for w in lattice_near(p):
        d = abs(p - w)
        best = d if best is None else best.min(d)
    return best


def lam_up(p, R):
    """upper bound for lambda on the disc |z - p| <= R."""
    R = arb(R)
    cands = []
    d = dist_lattice(p) - R
    if d > 0:
        cands.append(-2*d.log() + CG)
        # near-0 bound with the nearest lattice point
        for w in lattice_near(p):
            dw = abs(p - w)
            s_hi = (dw + R)/OM0
            if s_hi < 0.45 and dw - R > 0:
                cands.append(-2*(dw - R).log() + S.E_up(s_hi))
    # translation bounds near half-periods h: lambda(h + delta) <= lambda(h) + E_up(|delta|/om0) - log(1 - eps - |e_h| |delta|^2)
    for h, info in HALF[1:]:
        for w in lattice_near(p - h):
            dl = abs(p - h - w) + R
            sd = dl/OM0
            if sd < 0.45:
                den = 1 - S.eps_wp(sd) - info[2]*dl*dl
                if den > 0:
                    cands.append(info[1] + S.E_up(sd) - den.log())
    if not cands:
        raise ValueError('no bound')
    best = cands[0]
    for c in cands[1:]:
        best = best.min(c)
    return best


def lam_lo(p):
    """lower bound for lambda(p)."""
    cands = [LMIN]
    for w in lattice_near(p):
        dw = abs(p - w)
        if dw/OM0 < 0.45 and dw > 0:
            cands.append(-2*dw.log() - S.E_dn(dw/OM0))
    for h, info in HALF[1:]:
        for w in lattice_near(p - h):
            dl = abs(p - h - w); sd = dl/OM0
            if sd < 0.45:
                cands.append(info[1] - S.E_dn(sd) - (1 + S.eps_wp(sd) + info[2]*dl*dl).log())
    best = cands[0]
    for c in cands[1:]:
        best = best.max(c)
    return best


def Aball(x):
    return L.Aser(x, K=200) if float(arb(x).upper()) > 0.8 else L.Aser(x)


def bounds(rho, r):
    rho = arb(rho); r = arb(r)
    sr = rho.sqrt()
    y1 = r/sr
    assert y1 < 0.9
    Ax, Ay = Aball(sr*r), Aball(y1)
    Dab = (Ay - Ax)/2; Sab = (Ay + Ax)/2
    a = Aball(sr) if float(sr.upper()) < 0.97 else None
    if a is None:
        u = 1 - sr
        da = arb(0, 1)*(2*u.sqrt()/((1 + sr)*(1 + rho)).sqrt() - u.sqrt())/2 + (2*u.sqrt()/((1 + sr)*(1 + rho)).sqrt() + u.sqrt())/2
    else:
        da = VARPI/2 - a
    r2 = rho*rho; r4 = r**4
    wmax = r*r*((1 + r2*r4)*(1 + r2/r4)).sqrt()
    out = {}
    # c = i
    Cpp = -(1 + I)*da/2
    F_y = 2*lam_up(Cpp, Dab)                       # z(+,+), z(-,-): centre Cpp, radius Dab
    F_t = 2*lam_up(T0 + Cpp, Sab)                  # z(+,-), z(-,+)
    Nmax = wmax + (1 - r2)*r*r
    F_i = F_y.max(F_t) + Nmax.log()
    sig_i = 2*(lam_lo(T0 + Cpp) + lam_lo(Cpp)) + 2*rho.log()
    out['i'] = 2*F_i - sig_i + 8*KW + 4*(1/r).log()
    # c = 1
    F_m = 2*lam_up(TM - da, Sab).max(lam_up(TP - da, Sab))
    P1max = ((1 + r2)**2*r*r + 2*r2*(1 + r4))/(1 - r2)
    F_1 = F_m + (wmax + P1max).log()
    sig_1 = 2*(lam_lo(TP - da) + lam_lo(TM - da)) + 2*(rho*(1 + r2)/(1 - r2)).log()
    out['1'] = 2*F_1 - sig_1 + 8*KW + 4*(1/r).log()
    return out


def thr(rho, T):
    rho = arb(rho)
    ch = ((1 + rho*rho)/((1 - rho)**2)).max((1 + rho*rho)/(rho*rho)).max(arb(25))
    k = 2*arb(T)*arb(2).sqrt()
    return (k - 2)*ch.log() - k*LOG2


if __name__ == '__main__':
    if sys.argv[1] == 'cert':
        lo, hi, n = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
        rs = [float(x) for x in sys.argv[5].split(',')]
        for T in (arb(5)/2, arb(145)/2):
            worst = None; fails = []
            for j in range(n):
                a_, b_ = lo + (hi - lo)*j/n, lo + (hi - lo)*(j + 1)/n
                rho = arb((a_ + b_)/2, (b_ - a_)/2*(1 + 1e-9))
                best = {}
                for r in rs:
                    try:
                        bd = bounds(rho, r)
                    except (AssertionError, ValueError):
                        continue
                    for c in ('1', 'i'):
                        m = float((thr(rho, T) - bd[c]).lower())
                        if c not in best or m > best[c]: best[c] = m
                for c in ('1', 'i'):
                    m = best.get(c, -1e9)
                    if m <= 0: fails.append((a_, b_, c))
                    if worst is None or m < worst[0]: worst = (m, a_, b_, c)
            print('T=%s: [%g, %g], %d balls, r in %s: min margin %s; failing balls: %d %s' % (T, lo, hi, n, rs, worst, len(fails), fails[:4]))
    else:
        r = float(sys.argv[1])
        for x in sys.argv[2:]:
            rho = float(x)
            try:
                b = bounds(rho, r)
                print(rho, 'B_1 <= %.4f  B_i <= %.4f   thr_K1 %.4f  thr_K8 %.2f' % (float(b['1'].upper()), float(b['i'].upper()),
                      float(thr(rho, arb(5)/2).lower()), float(thr(rho, arb(145)/2).lower())))
            except (AssertionError, ValueError) as e:
                print(rho, 'n/a', repr(e))
