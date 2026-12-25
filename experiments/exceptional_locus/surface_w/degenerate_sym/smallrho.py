# Written with Claude (an AI model). Tier D. c0sym: the explicit (symbolic) bound of Lemma SR for small rho.
# All constants in arb ball arithmetic (python-flint); a bound is the upper end of its ball.
# Lattice of y^2 = x^3 + 4x: Lambda = omega0 Z[i], |omega0| = varpi/sqrt 2, area A = varpi^2/2, q = e^{-pi}.
# lambda normalised by lambda(z) + 2 log|z| -> 0 at 0.
import sys, math
from flint import arb, acb

import flint
flint.ctx.prec = 128
PI = arb.pi()
VARPI = arb(1)/4  # placeholder
VARPI = (arb(1)/4).gamma()**2/(2*(2*PI).sqrt())          # lemniscate constant 2.62205755...
OM0 = VARPI/arb(2).sqrt()                                 # |omega0|
Q2 = (-2*PI).exp()                                        # q^2 = e^{-2 pi}
LOG2 = arb(2).log()


def qsum_neglog1m(y):
    """upper bound for sum_{n>=1} -log(1 - q^{2n} y), y >= 0, q^2 y < 1/2:  <= sum q^{2n}y/(1-q^{2n}y) <= q^2 y/((1-q^2)(1-q^2 y))."""
    return Q2*y/((1 - Q2)*(1 - Q2*y))


def qsum_log1p(y):
    """upper bound for sum_{n>=1} log(1 + q^{2n} y) <= sum q^{2n} y = q^2 y/(1 - q^2)."""
    return Q2*y/(1 - Q2)


def E_up(s):
    """E_lambda(s) >= sup_{|u|<=s} (lambda(z) + 2 log|z|), u = z/omega0, s < 1/2.
    lambda + 2log|z| = 2 pi (Im u)^2 - 2 log|sin(pi u)/(pi u)| - 2 sum_n log|P_n(u)|."""
    s = arb(s)
    x = PI*s
    return 2*PI*s*s - 2*(x.sin()/x).log() + 4*qsum_neglog1m((2*PI*s).exp())


def E_dn(s):
    """E^-_lambda(s) >= sup_{|u|<=s} -(lambda(z) + 2 log|z|)."""
    s = arb(s)
    x = PI*s
    return 2*(x.sinh()/x).log() + 4*qsum_log1p((2*PI*s).exp()) + 4*qsum_neglog1m(arb(1))


def eps_wp(s):
    """>= sup_{|u|<=s} |z^2 wp(z) - 1|  (wp of Lambda), via wp = (pi/omega0)^2[-1/3 + sum_m csc^2(pi(u+mi)) - sum_{m!=0} csc^2(pi m i)]."""
    s = arb(s)
    x = PI*s
    main = x*x/(x.sin()**2) - 1 - x*x/3          # positive Taylor coefficients: sup at real |x|
    tail = arb(0)
    for m in range(1, 6):
        tail += 1/((PI*(m - s)).sinh()**2) + 1/((PI*m).sinh()**2)
    # m >= 6: 1/sinh^2 y = 4e^{-2y}/(1-e^{-2y})^2 <= 5 e^{-2y} (y >= 5); both sums, geometric in m
    tail += 2*5*(-2*PI*(6 - s)).exp()/(1 - (-2*PI).exp())
    return main + x*x*2*tail


def lam_min_lb():
    """lower bound for min lambda over the torus (elementary): lambda = -2 log(|omega0|/pi) + 2 pi b^2 - 2 log|sin pi u|
    - 2 sum log|P_n(u)| on the square |Re u|, |Im u| <= 1/2 (b = Im u); |sin pi u| <= cosh(pi b)."""
    # h(b) = 2 pi b^2 - 2 log cosh(pi b) on [0, 1/2]; |h'| <= 4 pi b + 2 pi <= 4 pi; grid 2000
    N = 2000
    hmin = None
    for k in range(N + 1):
        b = arb(k)/(2*N)
        h = (2*PI*b*b - 2*(PI*b).cosh().log()).lower()
        hmin = h if hmin is None else hmin.min(h)
    hmin = hmin - 4*PI/(4*N)                       # |h'| <= 2 pi; grid spacing 1/(2N), half-step 1/(4N)
    tail = 4*qsum_log1p(PI.exp()) + 4*qsum_neglog1m(arb(1))
    return -2*(OM0/PI).log() + hmin - tail


def A_up(rho):
    """A(sqrt rho) = int_0^sqrt(rho) dX/sqrt(1 - X^4) <= sqrt(rho)(1 + rho^2/(5(1 - rho^2)))."""
    rho = arb(rho)
    return rho.sqrt()*(1 + rho*rho/(5*(1 - rho*rho)))


def e_up(rho):
    """e(rho) = sum_{k>=1} a_k (4k+1)^2 rho^{2k} <= sum (4k+1) x^k = 4x/(1-x)^2 + x/(1-x), x = rho^2."""
    x = arb(rho)**2
    return 4*x/(1 - x)**2 + x/(1 - x)


def bounds(rho):
    rho = arb(rho)
    Ar = A_up(rho)
    sA = 2*Ar/OM0; sO = Ar/OM0
    e = e_up(rho)
    EA = E_up(sA); epA = eps_wp(sA)
    assert e < 1 and epA < 1 and sA < 0.5
    one = arb(1); r2 = rho*rho
    # sheet A
    fA_i = 3*LOG2 + 2*EA - 4*(1 - e).log() - (1 - r2).log()
    fA_1 = 3*LOG2 + 2*EA - 4*(1 - e).log() + 2*(1 + r2).log() - 3*(1 - r2).log()
    # sheet B: lambda(t0 + delta) <= log 2 + E(sB) - log(1 - eps_wp(sB)); |N_i^B| <= 2; |N_1^B| <= (1+r2) + ((1+r2)^2 + 4 r2)/(1-r2)
    lB = LOG2 + EA - (1 - epA).log()
    fB_i = 2*lB + LOG2
    fB_1 = 2*lB + ((1 + r2) + ((1 + r2)**2 + 4*r2)/(1 - r2)).log()
    # sigma(0) >= 6 log 2 - 4[E^-(sO) + log(1 + eps_wp(sO) + 2|delta|^2)] + log|E_c(0)|, |delta| <= A(sqrt rho)
    errO = E_dn(sO) + (1 + eps_wp(sO) + 2*Ar*Ar).log()
    sig_i = 6*LOG2 - 4*errO + 2*rho.log()
    sig_1 = 6*LOG2 - 4*errO + 2*(rho*(1 + r2)/(1 - r2)).log()
    lmin = lam_min_lb()
    KW = arb(3)/2*LOG2 - lmin
    out = {}
    for c, fA, fB, sg in (('1', fA_1, fB_1, sig_1), ('i', fA_i, fB_i, sig_i)):
        fmax = fA.max(fB)
        B0 = 2*fmax - sg
        out[c] = {'fA': float(fA.upper()), 'fB': float(fB.upper()), 'sigma0_lb': float(sg.lower()),
                  'B0': float(B0.upper()), 'B': float((B0 + 8*KW).upper()), 'Bball': B0 + 8*KW}
    out['KW_ub'] = float(KW.upper()); out['lam_min_lb'] = float(lmin.lower())
    out['sA'] = float(sA.upper()); out['e'] = float(e.upper()); out['epsA'] = float(epA.upper()); out['errO'] = float(errO.upper())
    return out


def thr(rho, T):
    """X-threshold for the box of size T (T = 5/2: K = 1 box; T = 145/2: committed K = 8 box), with
    L = log c_h >= log max(25, (1 + rho^2)/rho^2); exact constants: X < (2T sqrt2 - 2) L - 2T sqrt2 log 2."""
    rho = arb(rho)
    ch = ((1 + rho*rho)/(rho*rho)).max(arb(25))
    L = ch.log()
    k = 2*arb(T)*arb(2).sqrt()
    return (k - 2)*L - k*LOG2


def certify(lo, hi, nball, T):
    """cover [lo, hi] by nball log-spaced rho-balls; return the minimum margin thr - B (lower end), both c."""
    worst = None
    for j in range(nball):
        a = lo*(hi/lo)**(j/nball); b = lo*(hi/lo)**((j + 1)/nball)
        rho = arb((a + b)/2, (b - a)/2*(1 + 1e-9))
        bd = bounds(rho)
        for c in ('1', 'i'):
            m = thr(rho, T) - bd[c]['Bball']
            mlo = float(m.lower())
            if worst is None or mlo < worst[0]: worst = (mlo, a, b, c)
    return worst


if __name__ == '__main__' and sys.argv[1] == 'cert':
    lo, hi, n = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    for T in (arb(5)/2, arb(145)/2):
        print('T =', T, ': min margin over [%g, %g] (%d balls) =' % (lo, hi, n), certify(lo, hi, n, T))
    sys.exit(0)

if __name__ == '__main__':
    for r in sys.argv[1:]:
        rho = float(r)
        b = bounds(rho)
        ch = (1 + rho**2)/rho**2
        L = math.log(max(25.0, ch))
        b['thr_K1'] = 5.0711*L - 4.9013
        b['thr_K8'] = 203.06*L - 142.14
        print(rho, b)
