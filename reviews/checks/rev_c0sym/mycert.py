# Written with Claude (an AI model). rev_c0sym: reviewer's own ball-arithmetic certification of the right side of (R)
# on |t| = r for rho-balls, by direct evaluation of F on theta-balls (no use of c0sym's Lemmas E, G, SR, LR, Z).
# Model: C: V^2 = 1 - X^4, u = int dX/V from (0,1) (lemniscate sine), lattice L = (1+i) varpi Z[i].
# P1 = (sqrt(rho) t, e1 V0(sqrt(rho) t)), u1 = u0 or varpi - u0;  P2 = iota(P2*), P2* = (t/sqrt(rho), e2 V0(t/sqrt(rho))),
# iota(X, V) = (1/X, i V/X^2): u(iota P) = i u(P) + (1-i) varpi/2 (derived: iota^* du = i du, fixed point (1, 0), u = varpi/2).
# w = V1 V2 t^2 = e1 e2 i rho V0(X1) V0(Y).  Needs r < sqrt(rho) (then |X1|, |Y| < 1: no branch cuts).
# lambda_u(u) = -2 log|theta1(v | i)/(2 pi eta(i)^3)| + 2 pi (Im v)^2 - 2 log|w1|, v = u/w1, w1 = (1+i) varpi  (rigorous in arb).
import sys, math
from flint import arb, acb, ctx
ctx.prec = 96
USE2 = True
PI = arb.pi(); I = acb(0, 1)
VARPI = 2*acb.elliptic_rf(acb(0), acb(2), acb(1)).real
W1 = (1 + I)*VARPI
TAU = acb(0, 1)
TH1P = 2*acb.pi()*TAU.modular_eta()**3
LOGW1 = abs(W1).log()
LOG2 = arb(2).log()
def u0(X):
    # |X| < 0.92: power series A(X) = sum_k c_k X^(4k+1)/(4k+1), c_k = binom(2k,k)/4^k <= 1, with the tail
    # sum_{k>=K} <= |X|^(4K+1)/((4K+1)(1-|X|^4)) added as a complex error ball; otherwise Carlson R_F.
    X = acb(X)
    m = abs(X).upper()
    if m < 0.92:
        K = 120
        X4 = X**4; s = acb(0); c = arb(1); p = X
        for k in range(K):
            s += c*p/(4*k + 1)
            c = c*(2*k + 1)/(2*k + 2); p = p*X4
        tail = m**(4*K + 1)/((4*K + 1)*(1 - m**4))
        return s + acb(arb(0, tail), arb(0, tail))
    return X*acb.elliptic_rf(1 - X*X, 1 + X*X, acb(1))
def V0(X):
    return (1 - X*X).sqrt()*(1 + X*X).sqrt()
def lam(u):
    v = u/W1
    a = math.floor(float(v.real.mid()) + 0.5); b = math.floor(float(v.imag.mid()) + 0.5)
    v = v - acb(a, b)                       # periodicity of lambda: exact shift by a lattice vector
    th = acb.modular_theta(v, TAU)[0]
    return -2*abs(th/TH1P).log() + 2*PI*v.imag*v.imag - 2*LOGW1
def KW_upper():
    # K_W <= (3/2) log 2 - min lambda_z  (lambda_z = lambda_u + 2 log 2); min lambda_z >= -2 log(|om0|/pi) + min h - tails,
    # h(b) = 2 pi b^2 - 2 log cosh(pi b) on [0, 1/2], minimised by ball evaluation on 400 subintervals (rigorous).
    om0 = VARPI/arb(2).sqrt()
    hmin = None
    for k in range(400):
        b = arb((k + 0.5)/800, 0.5/800*(1 + 1e-12))
        h = 2*PI*b*b - 2*(PI*b).cosh().log()
        hmin = h.lower() if hmin is None else hmin.min(h.lower())
    q = (-PI).exp()
    # -4 sum log(1 + q^(2n-1)) >= -4 sum q^(2n-1) = -4 q/(1-q^2);  4 sum log(1 - q^(2n)) >= -4 sum q^(2n)/(1-q^(2n)) >= -4 q^2/(1-q^2)^2
    tails = 4*q/(1 - q*q) + 4*q*q/(1 - q*q)**2
    lmin = -2*(om0/PI).log() + hmin - tails
    return arb(3)/2*LOG2 - lmin, lmin
def Fmax_ball(rho, r, th, c):
    """upper bound (arb) of max over the two H-points of F = lam(z_1) + lam(z_tau3) + log|N_c| at t = r e^{i th} (balls)."""
    sr = rho.sqrt()
    t = r*(I*th).exp()
    X1 = sr*t; Y = t/sr
    a1 = u0(X1); b = u0(Y); uO = u0(acb(sr))
    u1 = {1: a1, -1: VARPI - a1}
    u2 = {1: I*b + (1 - I)*VARPI/2, -1: I*(VARPI - b) + (1 - I)*VARPI/2}
    wA = I*rho*V0(X1)*V0(Y)
    if c == 1:
        P = ((1 + rho*rho)**2*t*t - 2*rho*rho*(1 + t**4))/(1 - rho*rho)
    else:
        P = (1 - rho*rho)*t*t
    cc = acb(1) if c == 1 else I
    z = {(e1, e2): u1[e1] + cc*u2[e2] - (1 + cc)*uO for e1 in (1, -1) for e2 in (1, -1)}
    FA = lam(z[(1, 1)]) + lam(z[(-1, -1)]) + abs(wA - P).log()
    FB = lam(z[(1, -1)]) + lam(z[(-1, 1)]) + abs(-wA - P).log()
    return FA.max(FB)
def comb_series(rho, t, s1, k2, K=150):
    """s1*A(sqrt(rho) t) + k2*A(t/sqrt(rho)) as ONE power series in t (avoids the ball-dependency blow-up of the
    difference alpha - beta when rho -> 1); |s1| = |k2| = 1; tail <= 2 m^(4K+1)/((4K+1)(1 - m^4)), m = |t|/sqrt(rho)."""
    sr = rho.sqrt()
    t4 = t**4; p = t; s = acb(0); c = arb(1)
    a = sr; b = 1/sr; a4 = a**4; b4 = b**4      # a^n, b^n with n = 4k+1
    for k in range(K):
        s += c/(4*k + 1)*p*(s1*a + k2*b)
        c = c*(2*k + 1)/(2*k + 2); p = p*t4; a = a*a4; b = b*b4
    m = (abs(t)/sr).upper()
    assert m < 0.95
    tail = 2*m**(4*K + 1)/((4*K + 1)*(1 - m**4))
    return s + acb(arb(0, tail), arb(0, tail))
def Fmax_ball2(rho, r, th, c):
    """as Fmax_ball, with z(e1,e2) = (s1 alpha + i c s2 beta) + K(e1,e2) computed by comb_series."""
    sr = rho.sqrt()
    t = r*(I*th).exp()
    X1 = sr*t; Y = t/sr
    uO = u0(acb(sr))
    cc = acb(1) if c == 1 else I
    wA = I*rho*V0(X1)*V0(Y)
    if c == 1:
        P = ((1 + rho*rho)**2*t*t - 2*rho*rho*(1 + t**4))/(1 - rho*rho)
    else:
        P = (1 - rho*rho)*t*t
    z = {}
    for e1 in (1, -1):
        for e2 in (1, -1):
            Kc = (VARPI if e1 == -1 else 0) + cc*I*(VARPI if e2 == -1 else 0) + cc*(1 - I)*VARPI/2 - (1 + cc)*uO
            z[(e1, e2)] = comb_series(rho, t, e1, cc*I*e2) + Kc
    FA = lam(z[(1, 1)]) + lam(z[(-1, -1)]) + abs(wA - P).log()
    FB = lam(z[(1, -1)]) + lam(z[(-1, 1)]) + abs(-wA - P).log()
    return FA.max(FB)
def sigma0_ball(rho, c):
    sr = rho.sqrt(); uO = u0(acb(sr))
    cc = acb(1) if c == 1 else I
    u1 = {1: acb(0), -1: acb(VARPI)}
    u2 = {1: (1 - I)*VARPI/2, -1: I*VARPI + (1 - I)*VARPI/2}
    s = sum((lam(u1[e1] + cc*u2[e2] - (1 + cc)*uO) for e1 in (1, -1) for e2 in (1, -1)), acb(0))
    w = I*rho
    P = (-2*rho*rho/(1 - rho*rho)) if c == 1 else acb(0)
    return s.real + abs(w*w - P*P).log()
def thr(rho, T, ch_min=25):
    ch = ((1 + rho*rho)/((1 - rho)**2)).max((1 + rho*rho)/(rho*rho)).max(arb(ch_min))
    k = 2*arb(T)*arb(2).sqrt()
    return (k - 2)*ch.log() - k*LOG2
def B_upper(rho, r, nth, KW, c):
    """upper bound of 2 max_{|t|=r} F - sigma(0) + 8 K_W + 4 log(1/r) for the rho-ball, theta split in nth balls,
    bisecting a theta-ball whose F-bound is not finite."""
    r = arb(r)
    fm = None
    stack = [(2*math.pi*k/nth, 2*math.pi*(k + 1)/nth) for k in range(nth)]
    n_eval = 0
    while stack:
        a, b = stack.pop()
        th = arb((a + b)/2, (b - a)/2*(1 + 1e-9))
        try:
            v = (Fmax_ball2 if USE2 else Fmax_ball)(rho, r, th, c).real
        except ValueError:
            v = arb('nan')
        n_eval += 1
        if not v.is_finite() or (fm is not None and v.upper() > fm.upper() + 50 and b - a > 1e-6):
            if b - a < 1e-7: raise ValueError('theta refinement failed')
            m = (a + b)/2; stack += [(a, m), (m, b)]; continue
        fm = v if fm is None else fm.max(v)
    return 2*fm - sigma0_ball(rho, c) + 8*KW + 4*(1/r).log(), n_eval
def _main():
    KW, lmin = KW_upper()
    print('K_W <=', KW.upper(), '  min lambda_z >=', lmin.lower())
    mode = sys.argv[1]
    if mode == 'point':
        rho = arb(sys.argv[2]) if '/' not in sys.argv[2] else arb(int(sys.argv[2].split('/')[0]))/int(sys.argv[2].split('/')[1])
        r = float(sys.argv[3]); nth = int(sys.argv[4])
        for c in (1, 'i'):
            B, ne = B_upper(rho, r, nth, KW, c)
            print('rho', sys.argv[2], 'c', c, 'B <=', float(B.upper()), 'evals', ne)
    elif mode == 'sr':
        n = int(sys.argv[2]); x0, x1 = -4.0, -1.0
        balls = [(10**(x0 + (x1 - x0)*j/n), 10**(x0 + (x1 - x0)*(j + 1)/n)) for j in range(n)]
        balls[-1] = (balls[-1][0], 0.1)
        run_list(balls, lambda a: 0.5*math.sqrt(a), 64, KW, 'SR [1e-4, 0.1], r = sqrt(rho_lo)/2:')
    elif mode == 'lr':
        n = int(sys.argv[2]); x0, x1 = -12.0, math.log10(0.005)
        eps = [10**(x0 + (x1 - x0)*j/n) for j in range(n + 1)]
        balls = [(1 - eps[j + 1], 1 - eps[j]) for j in range(n)]
        run_list(balls, lambda a: 0.25, 64, KW, 'LR [0.995, 1 - 1e-12], r = 1/4:')
    else:
        lo, hi, n, r, nth = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6])
        worst = {}
        todo = [(lo + (hi - lo)*j/n, lo + (hi - lo)*(j + 1)/n, c) for j in range(n) for c in (1, 'i')]
        nb = 0
        while todo:
            a_, b_, c = todo.pop()
            rho = arb((a_ + b_)/2, (b_ - a_)/2*(1 + 1e-9))
            if True:
                try:
                    B, ne = B_upper(rho, r, nth, KW, c)
                except ValueError:
                    if b_ - a_ < 1e-9: print('FAIL', a_, b_, c); continue
                    m_ = (a_ + b_)/2; todo += [(a_, m_, c), (m_, b_, c)]; continue
                nb += 1
                m72 = (thr(rho, arb(145)/2) - B).lower()
                m52 = (thr(rho, arb(5)/2, 625) - B).lower()
                bu = float(B.upper())
                w = worst.setdefault(c, [1e9, 1e9, -1e9])
                w[0] = min(w[0], float(m72)); w[1] = min(w[1], float(m52)); w[2] = max(w[2], bu)
        print('balls used', nb)
        print('[%g, %g] %d rho-balls r=%g: per c: [min margin T=72.5 (c_h>=25), min margin T=5/2 (c_h>=625), max B]' % (lo, hi, n, r), worst)
def run_list(balls, rfun, nth, KW, label):
    todo = [(a_, b_, c) for (a_, b_) in balls for c in (1, 'i')]
    worst = {}; nb = 0
    while todo:
        a_, b_, c = todo.pop()
        rho = arb((a_ + b_)/2, (b_ - a_)/2*(1 + 1e-9))
        r = rfun(a_)
        try:
            B, ne = B_upper(rho, r, nth, KW, c)
        except ValueError:
            if b_ - a_ < 1e-15*(1 - b_ + 1e-300): print('FAIL', a_, b_, c); continue
            m_ = (a_ + b_)/2; todo += [(a_, m_, c), (m_, b_, c)]; continue
        nb += 1
        m72 = float((thr(rho, arb(145)/2) - B).lower()); m52 = float((thr(rho, arb(5)/2) - B).lower())
        w = worst.setdefault(c, [1e9, None, 1e9, None])
        if m72 < w[0]: w[0], w[1] = m72, (a_, b_)
        if m52 < w[2]: w[2], w[3] = m52, (a_, b_)
    print(label, 'balls used', nb, 'per c: [min margin T=72.5, at, min margin T=5/2 (c_h >= 25 and the rho bounds), at]', worst, flush=True)
if __name__ == '__main__' and sys.argv[1] in ('sr', 'lr'):
    pass

if __name__ == '__main__':
    _main()
