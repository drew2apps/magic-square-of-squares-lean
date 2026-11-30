#!/usr/bin/env python3
"""X9: genus-1 quotients of the genus-2 curves Y^2 = d F(s), F a sextic product of the forms that is reciprocal
(s^6 F(1/s) = F(s)), so that (s, Y) -> (1/s, Y/s^3) is an involution over Q.  With U = s + 1/s and F(s) = s^3 G(U):
   E+ : Y1^2 = d G(U) (U + 2),  Y1 = Y (s + 1)/s^2;      E- : Y2^2 = d G(U) (U - 2),  Y2 = Y (s - 1)/s^2
(Cassels-Flynn, ch. 14; checked here by expanding).  At a solution, U0 = s0 + 1/s0 lies in iQ and sigma(U0) = -U0,
so each quotient is a curve over Q in the situation of SECOND_DESCENT.md section 3, with the quartic G(U)(U +- 2)
(rational root -+2).  The class of F(s0) is that of F at the degenerate tuple of the same case.
Same tests as routes.py (2-Selmer bounds over the 2-power class, both twists) and verify_eq.py (step 8), with
t recovered from U = i w by t = -(w +- sqrt(w^2 + 4))/2.

Written by an AI model (X9), not read by a person.
usage: python3 sextic.py OUT.jsonl m,n [...]
"""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys, json
from fractions import Fraction as Fr
from math import isqrt
sys.path.insert(0, str(_I16A_HERE))
import routes
from routes import pmul, gauss_eval, rational_class_gauss, sqf, weierstrass, pari_curve, isoclass, analyse_curve, peval
import verify_eq
from verify_eq import classify_t, nf, I, P
pari = routes.pari

def factors(m, n):
    D = m * m - n * n; S = m * m + n * n
    return {1: [Fr(m), Fr(-n)], 2: [Fr(m), Fr(n)], 3: [Fr(n), Fr(m)], 4: [Fr(n), Fr(-m)], 5: [Fr(1), Fr(-1)], 6: [Fr(1), Fr(1)],
            '+': [Fr(S), Fr(-2 * D), Fr(S)], '-': [Fr(S), Fr(2 * D), Fr(S)]}

SEXTICS = [(1, 2, 3, 4, '+'), (1, 2, 3, 4, '-'), (1, 4, '+', '-'), (2, 3, '+', '-')]

def G_of(F):
    assert len(F) == 7 and all(F[k] == F[6 - k] for k in range(7)), 'not reciprocal'
    f3, f4, f5, f6 = F[3], F[4], F[5], F[6]
    # G(U) = f6 (U^3 - 3U) + f5 (U^2 - 2) + f4 U + f3
    return [f3 - 2 * f5, f4 - 3 * f6, f5, f6]

def check_G(F, G):
    # F(s) == s^3 G(s + 1/s) as polynomials: compare at 9 rational points
    for s in [Fr(k, 3) for k in range(1, 10)]:
        U = s + 1 / s
        assert peval(F, s) == s ** 3 * peval(G, U)

def step8(m, n, Q, r, d):
    """verify_eq.run with a given quartic in U and the t-recovery for U."""
    Qd = [d * c for c in Q]
    ai, A = weierstrass(Qd, r)
    a2, a4, a6 = P(ai[1]), P(ai[3]), P(ai[4]); A = P(A); rr = P(r)
    EK = pari.ellinit([0, a2, 0, a4, a6], nf)
    tor = pari.elltors(EK); order = int(tor[0]); struct = [int(c) for c in tor[1]]
    pts = [[0]]
    for g, o in zip(tor[2], struct):
        mult = [[0]]
        for k in range(1, o): mult.append(pari.elladd(EK, mult[-1], g))
        pts = [pari.elladd(EK, p0, q0) for p0 in pts for q0 in mult]
    x = pari('x'); f = x ** 3 + a2 * x ** 2 + a4 * x + a6; Dn = 2 * rr * x + A
    cand = [rr, P(0), P(2), P(-2)]
    def add_x(xv):
        if xv != 0: cand.append(rr + A / xv)
    ident = 0
    for T in pts:
        if T == pari('[0]'):
            add_x(-A / rr); continue
        x0, y0 = T[0] * pari('Mod(1, y^2+1)'), T[1] * pari('Mod(1, y^2+1)')
        add_x(x0)
        hD = (-A * x + (a2 + x + x0) * Dn) * (x - x0) ** 2
        pol = f * Dn - hD if y0 == 0 else ((f + y0 ** 2) * Dn - hD) ** 2 - 4 * y0 ** 2 * f * Dn ** 2
        if pol == 0: ident += 1; continue
        for rt in pari.nfroots(nf, pari.lift(pol)):
            add_x(pari.Mod(rt, pari('y^2+1')) if str(pari.type(rt)) != 't_POLMOD' else rt)
    ts = {}
    for U in cand:
        ul = pari.lift(U * pari('Mod(1, y^2+1)'))
        if pari.polcoef(ul, 0, pari('y')) != 0: continue        # U must be in iQ
        w = Fr(str(pari.polcoef(ul, 1, pari('y'))))
        z = w * w + 4
        if not (isqrt(z.numerator) ** 2 == z.numerator and isqrt(z.denominator) ** 2 == z.denominator): continue
        rz = Fr(isqrt(z.numerator), isqrt(z.denominator))
        for t in (-(w + rz) / 2, -(w - rz) / 2):
            ts[str(t)] = classify_t(m, n, t)
    ts['0'] = classify_t(m, n, Fr(0))       # s = 0 is U = infinity (x = 0 is skipped above)
    return dict(torsion_K=struct, identities=ident, rational_t=ts,
                status='identity' if ident else ('ALERT' if 'SOLUTION' in ts.values() else 'closed'))

def run(m, n):
    S = m * m + n * n; sqtype = isqrt(S) ** 2 == S
    fac = factors(m, n); out = []
    for key in SEXTICS:
        F = [Fr(1)]
        for k in key: F = pmul(F, fac[k])
        G = G_of(F); check_G(F, G)
        if sqtype:
            a, b = gauss_eval(F, Fr(0), Fr(-1)); cases = [('t=+-1', rational_class_gauss(a, b))]
        else:
            cases = [('t=0', abs(sqf(F[0]))), ('t=inf', abs(sqf(F[-1])))]
        for sign in (+1, -1):
            Q = pmul(G, [Fr(2 * sign), Fr(1)])            # G(U)(U + 2 sign), root -2 sign
            r = Fr(-2 * sign)
            even = all(Q[k] == 0 for k in range(1, len(Q), 2))
            for cname, d in cases:
                rec = dict(pair=[m, n], sextic=''.join(map(str, key)), quotient='E+' if sign > 0 else 'E-', case=cname, d=d, even=even)
                if d is None:
                    rec['status'] = 'class not rational'; out.append(rec); continue
                for tw in (1, -1):
                    ai, A = weierstrass([tw * d * c for c in Q], r)
                    E = pari.ellminimalmodel(pari_curve(ai))
                    mem = [analyse_curve(Fx) for Fx in isoclass(E)]
                    r2 = dict(rec, twist=tw, E=[str(c) for c in E[:5]], members=mem, min_sel=min(c['sel'] for c in mem))
                    if r2['min_sel'] == 0 and not even:
                        r2['step8'] = step8(m, n, Q, r, d)
                    out.append(r2)
    return out

if __name__ == '__main__':
    fo = open(sys.argv[1], 'a')
    for a in sys.argv[2:]:
        m, n = map(int, a.split(','))
        for rec in run(m, n):
            fo.write(json.dumps(rec) + '\n'); fo.flush()
        print(a, 'done', flush=True)
