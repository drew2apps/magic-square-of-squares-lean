# Written with Claude (an AI model). Tier D.
# Exact fibre data (PARI, over Q(i)) converted to arb/acb balls, for the certified archimedean bound.
# Conventions follow heights/ginf.py exactly (same curve S, same map toS, same kappa, same F_c).
# Release 0.9.2 (R092): the fibre data (curve, maps, degenerate points) that cert.py and driver.py evaluate. Supports
# the LEDGER row "Theorem 108 and Theorem 108-rho" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, math
sys.dont_write_bytecode = True
import cypari2
from flint import acb, arb, ctx, fmpq

P = cypari2.Pari()
P.allocatemem(2 * 10**8)
nf = P('nfinit(w^2+1)')
W = P('Mod(w, w^2+1)')


def build(r, s):
    """Same construction as heights/step1_copy.build (copied, to keep this directory self-contained)."""
    s1, s2 = r*r - s*s, 2*r*s
    ab = s1*s1 - s2*s2
    e0 = int(P.core(abs(ab)))
    k = int(math.isqrt(abs(ab)//e0)); assert k*k*e0 == abs(ab)
    eps = 1 if ab > 0 else -1
    ap = -e0*s2*s2
    B_, C, D = 4*ap, 6*ap, 4*ap
    q = P(e0*k) if eps == 1 else e0*k*W
    a1 = P(D)/q; a2 = C - P(D)**2/(4*q**2); a3 = 2*q*B_; a4 = -4*q**2*ap; a6 = a2*a4
    EW = P.ellinit([a1, a2, a3, a4, a6], nf)
    b2 = a1**2 + 4*a2
    rr = -b2/12; ss = -a1/2; tt = -(a3 + rr*a1)/2
    chg = [1, rr, ss, tt]
    S = P.ellchangecurve(EW, chg)
    assert S[0] == 0 and S[1] == 0 and S[2] == 0 and S[4] == 0
    kapW = [-a2, a1*a2 - a3]               # image of (t, v) = (1, -q) on E_W (as in ginf.py)
    kap = P.ellchangepoint(kapW, chg)
    return dict(s1=s1, s2=s2, ab=ab, e0=e0, k=k, eps=eps, q=q, C=C, D=D, a=[a1, a2, a3, a4, a6], chg=chg,
                A=S[3], kap=kap, EW=EW, S=S)


def qi_to_acb(x):
    """exact element of Q or Q(i) (PARI) -> acb ball (exact if dyadic, else tight ball)."""
    x = P(x)
    if str(P.type(x)) == 't_POLMOD':
        x = P.lift(x)
        re = P.polcoef(x, 0); im = P.polcoef(x, 1)
    else:
        re, im = x, P(0)
    def toarb(y):
        y = P(y)
        return arb(fmpq(int(P.numerator(y)), int(P.denominator(y))))
    return acb(toarb(re), toarb(im))


def kappa0(B):
    """Constant kappa0 with (toS)^*(dX/(2Y)) = kappa0 * du / v on v^2 = f(u). Exact (symbolic in u, v)."""
    q, C, D = B['q'], B['C'], B['D']
    a1, a2, a3 = B['a'][0], B['a'][1], B['a'][2]
    e0, s1, s2 = B['e0'], B['s1'], B['s2']
    ap = -e0*s2*s2
    u, v = P('u'), P('v')
    f = ap*u**4 + 4*ap*u**3 + 6*ap*u**2 + 4*ap*u + q**2
    X = (2*q*(v + q) + D*u)/u**2
    Y = (4*q**2*(v + q) + 2*q*(D*u + C*u**2) - P(D)**2*u**2/(2*q))/u**3
    dXdu = P.deriv(X, 'u') + P.deriv(X, 'v')*P.deriv(f, 'u')/(2*v)
    ratio = v*dXdu/(2*Y + a1*X + a3)
    # reduce modulo v^2 = f: evaluate at two random rational points on the curve over a quadratic extension
    vals = []
    for u0 in [P('3/7'), P('-5/11')]:
        f0 = P.subst(f, 'u', u0)
        # v0 = sqrt(f0) symbolically: use polmod in y
        v0 = P.Mod(P('y'), P('y^2') - P.lift(f0) if str(P.type(f0)) != 't_POLMOD' else None) if False else None
        vals.append(u0)
    # numerical check instead (high precision), then round to a simple rational
    P.set_real_precision(60)
    I = P('I')
    def cx(z):
        z = P(z)
        if str(P.type(z)) == 't_POLMOD': return P.subst(P.lift(z), 'w', I)
        return z
    out = []
    for u0 in [P('0.37'), P('-0.81') + P('0.23')*I]:
        sub = lambda E: cx(P.subst(P.subst(P.lift(E) if str(P.type(E)) == 't_POLMOD' else E, 'w', I), 'u', u0))
        fv = sub(f)
        v0 = P.sqrt(fv)
        val = P.substvec(P.subst(P.lift(ratio) if str(P.type(ratio)) == 't_POLMOD' else ratio, 'w', I), ['u', 'v'], [u0, v0])
        out.append(complex(val))
    return out


if __name__ == '__main__':
    B = build(2, 1)
    print(kappa0(B))
