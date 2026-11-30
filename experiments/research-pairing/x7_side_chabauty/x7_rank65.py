"""Written by an AI model (X7), not read by a person.

(6,5): is D2 = [(x^2+x-1, x+2)] independent of P = [(2,6) - oo] in J(Q)?  3-adic logarithms: log P = int_oo^{(2,6)}
(tiny, disk of the Weierstrass point (rho,0), rho = 2 mod 3); E = 128 D2 + P + T lies in the kernel of reduction
mod 3 (computed in J(F_3)), so log D2 = (log E - log P)/128 with log E a sum of tiny integrals (disk of oo, or
Weierstrass disks).  If the 2x6 matrix (log P, log D2) has rank 2, P and D2 are independent and rank J(Q) = 2
(the descent bound).  Usage: python3 -I x7_rank65.py > x7_rank65.txt
"""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cypari2
import x7_cantor as CA
pari = CA.pari
p, PREC, TERMS = 3, 240, 90
print('# Written by an AI model (X7), not read by a person.')
V = lambda n: pari('2*polchebyshev(%d,1,x/2)' % n)
Dt = V(6) ** 2 + V(6) * V(5) + 1
F = (pari('x') + 2) * Dt
g = 6
O = pari('O(%d^%d)' % (p, PREC))


def val(a):
    a = pari(a)
    if a == 0:
        r = pari.padicprec(a, p)
        return 10 ** 6 if str(pari.type(r)) == 't_INFINITY' else int(r)
    return int(pari.valuation(a, p))


def weierstrass_series(r):
    z = pari('z')
    G = pari.subst(F, 'x', r + z)
    assert val(pari.polcoef(G, 0, 'z')) >= PREC - 5
    G = sum(pari.polcoef(G, j, 'z') * z ** j for j in range(1, int(pari.poldegree(G, 'z')) + 1))
    zs = pari.subst(pari.serreverse(pari.Ser(G, 'z', TERMS + 2)), 'z', pari('s'))
    xs = r + zs
    dz = pari.deriv(zs, 's')
    return [[pari.polcoef(xs ** i * dz, k, 's') for k in range(TERMS)] for i in range(g)]


def infinity_series():
    u = pari('u')
    Fr = pari.subst(pari.polrecip(F), 'x', u)
    U = pari.subst(pari.serreverse(u / pari.Ser(Fr, 'u', TERMS + 3)), 'u', pari('S'))
    dU = pari.deriv(U, 'S')
    return [[pari.polcoef(-pari('S') * U ** (g - 2 - i) * dU, k, 'S') for k in range(TERMS)] for i in range(g)]


roots = pari.polrootspadic(F, p, PREC)
rho = [r for r in roots if int(pari.truncate(r)) % 3 == 2][0]
Srho = weierstrass_series(rho)
SW = weierstrass_series(pari(-2) + O)
Sinf = infinity_series()


def lam(S, i, y):
    return sum(S[i][k] * y ** (2 * k + 1) / (2 * k + 1) for k in range(TERMS))


def vext(alpha, d):
    return val(pari.norm(alpha)) / d


# disk of (0, y0), y0 = sqrt(10) = 1 mod 3: parameter s = x, y(s) = y0 sqrt(F(s)/10); w_i = s^i ds/(2 y(s))
y0 = pari.sqrt(pari(10) + O)
if int(pari.truncate(y0)) % 3 != 1:
    y0 = -y0
sv = pari('s')
Fs = pari.Ser(pari.subst(F, 'x', sv), 's', TERMS + 2)
ys = y0 * pari.sqrt(Fs / 10)
S0 = [[pari.polcoef(sv ** i / (2 * ys), k, 's') for k in range(TERMS)] for i in range(g)]


def lam0(i, s_):
    return sum(S0[i][k] * s_ ** (k + 1) / (k + 1) for k in range(TERMS))


def integral(D):
    a, b = D
    tot = [pari(0)] * g
    n1 = n2 = 0
    fa = pari.factorpadic(a, p, PREC)
    for h, e in zip(fa[0], fa[1]):
        e = int(e)
        d = int(pari.poldegree(h))
        xr = pari.Mod(pari('x'), h)
        yr = pari.subst(b, 'x', xr)
        if vext(xr, d) < 0:
            S, par = Sinf, xr ** g / yr
        elif vext(xr - 2, d) > 0:
            S, par = Srho, yr
        elif vext(xr + 2, d) > 0:
            S, par = SW, yr
        elif vext(xr, d) > 0:
            # disk of (0, +-1): sign +1 if y = y0 (mod 3), -1 if y = -y0 (use the involution)
            if vext(yr - y0, d) > 0:
                sg = 1
                n1 += e * d
            elif vext(yr + y0, d) > 0:
                sg = -1
                n2 += e * d
            else:
                raise RuntimeError('unexpected y in the disk of x = 0')
            for i in range(g):
                vv = sg * lam0(i, xr)
                tot[i] += e * (pari.trace(vv) if d > 1 else (pari.lift(vv) if str(pari.type(vv)) == 't_POLMOD' else vv))
            continue
        else:
            raise RuntimeError('point in a disk without base point: factor degree %d' % d)
        for i in range(g):
            vv = lam(S, i, par)
            tot[i] += e * (pari.trace(vv) if d > 1 else (pari.lift(vv) if str(pari.type(vv)) == 't_POLMOD' else vv))
    if n1 != n2:
        raise RuntimeError('unpaired points in the disks (0,+-1): %d, %d' % (n1, n2))
    return tot


P = CA.point_div(2, 6)
T = CA.point_div(-2, 0)
D2 = (pari('x^2+x-1'), pari('x+2'))
assert CA.is_zero(CA.add(CA.mul(128, (D2[0] * pari('Mod(1,3)'), D2[1] * pari('Mod(1,3)')), F * pari('Mod(1,3)'), g),
                         CA.add((pari('x') - 2 * pari('Mod(1,3)'), 6 * pari('Mod(1,3)')),
                                (pari('x') + 2 * pari('Mod(1,3)'), pari('Mod(0,3)')), F * pari('Mod(1,3)'), g),
                         F * pari('Mod(1,3)'), g))
print('128 D2 + P + T = 0 in J(F_3): ok')
E = CA.add(CA.add(CA.mul(128, D2, F, g), P, F, g), T, F, g)
print('E = 128 D2 + P + T: Mumford degree %d, coefficient size %d digits' % (int(pari.poldegree(E[0])), max(len(str(c)) for c in pari.Vec(E[0]))))
logP = integral(P)
logE = integral(E)
logD2 = [(logE[i] - logP[i]) / 128 for i in range(g)]
print('valuations log P :', [val(t) for t in logP])
print('valuations log D2:', [val(t) for t in logD2])
M = pari.matrix(2, g, logP + logD2)
minors = [val(logP[i] * logD2[j] - logP[j] * logD2[i]) for i in range(g) for j in range(i + 1, g)]
print('valuations of the 2x2 minors of (log P; log D2):', minors)
mn = min(minors)
print('min minor valuation %d; precision of the logs about %d' % (mn, min(int(pari.padicprec(t, p)) for t in logP + logD2 if str(pari.type(pari.padicprec(t, p))) != 't_INFINITY')))
# consistency checks of the integration on other divisors with known logarithm
checks = [('2P (kernel of reduction)', CA.mul(2, P, F, g), [2 * t for t in logP]),
          ('3P + T', CA.add(CA.mul(3, P, F, g), T, F, g), [3 * t for t in logP]),
          ('256 D2 (kernel of reduction)', CA.mul(256, D2, F, g), [256 * t for t in logD2]),
          ('128 D2 + 3P + T', CA.add(CA.add(CA.mul(128, D2, F, g), CA.mul(3, P, F, g), F, g), T, F, g),
           [128 * a + 3 * b for a, b in zip(logD2, logP)])]
allok = True
for name, D, expect in checks:
    I = integral(D)
    d = [val(I[i] - expect[i]) for i in range(g)]
    ok = min(d) >= 20
    allok &= ok
    print('check %s: valuations of (integral - expected): %s -> %s' % (name, d, 'ok' if ok else 'MISMATCH'))
print('RESULT:', ('independent (rank J(Q) = 2)' if mn < 40 else 'proportional to working precision (undecided)')
      if allok else 'checks failed: no conclusion')
print('# end')
