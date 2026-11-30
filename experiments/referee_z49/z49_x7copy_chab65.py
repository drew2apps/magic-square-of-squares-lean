"""Written by an AI model (X7), not read by a person.

Chabauty-Coleman at p = 3 for C: y^2 = F(x) = (x + 2) Dt6(x), Dt6 = V_6^2 + V_6 V_5 + 1 (genus 6), the quotient
2(1+c)D(c) of the family (K, m) = (6, 5), e1 = e3 = +1.  Inputs: rank J(Q) = 2 (x7_descent_run.txt: <= 2, bnfcertify;
x7_rank65.txt: P = [(2,6) - oo] and D2 = [(x^2+x-1, x+2)] have independent 3-adic logarithms).
C(F_3) = {oo, (1,0), (2,0), (0,1), (0,2)}.  Disks and base points (integrals from oo):
  oo: oo (0);  (1,0): W = (-2,0) (0, 2-torsion);  (2,0): (rho,0) (0, 2-torsion), contains P+- = (2,+-6);
  (0,1): Q0 = (0, y0), y0 = sqrt(10) = 1 mod 3, I0 = int_oo^{Q0} = log(512 [Q0 - oo]) / 512, the multiple computed
         exactly over Q(sqrt 10) (512[Q0 - oo] reduces to 0 mod 3); checked against a second base point
         Q0' = (-3, sqrt(-64079)) of the same disk: I0' - I0 must equal the tiny integral from Q0 to Q0';
  (0,2): the image of (0,1) under the involution (rational points correspond).
Ann = {c : c.log P = c.log D2 = 0}; per disk an integral c in Ann and Strassmann's theorem (as in x7_chabauty.py).
The pair integration (integral2) builds its series as Python lists of POLMODs: a PARI series in t with POLMOD
coefficients in x is unsafe (x has the highest variable priority); an earlier version made that mistake and
failed the base-point cross-check; it is checked here by R + T (same logarithm, other support) and the second
base point.  The multiples 512[Q0 - oo], 512[Q0' - oo] are cached in cache_R512_Q0.txt, cache_R512_Q1.txt
(recomputed if absent: about 3 and 15 minutes).
Usage: python3 -I x7_chabauty65.py > x7_chabauty65.txt   (about 5 minutes with the caches)
"""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[1]
import sys, os
sys.dont_write_bytecode = True
sys.dont_write_bytecode = True; sys.path.insert(0, str(_I16A_ROOT / 'experiments/research-pairing/x7_side_chabauty'))   # z49: import X7's x7_cantor read-only
import x7_cantor as CA
pari = CA.pari
p, PREC, TERMS = 3, 240, 90
print('# Written by an AI model (X7), not read by a person. [z49 copy: prints I0, logP, logD2; caches read from x7/]')
V = lambda n: pari('2*polchebyshev(%d,1,x/2)' % n)
Dt = V(6) ** 2 + V(6) * V(5) + 1
F = (pari('x') + 2) * Dt
g = 6
O = pari('O(%d^%d)' % (p, PREC))
X = pari('x')


def prec(a):
    r = pari.padicprec(pari(a), p)
    return 10 ** 6 if str(pari.type(r)) == 't_INFINITY' else int(r)


def val(a):
    a = pari(a)
    if a == 0:
        return prec(a)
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
y0 = pari.sqrt(pari(10) + O)
if int(pari.truncate(y0)) % 3 != 1:
    y0 = -y0
sv = pari('s')
ys = y0 * pari.sqrt(pari.Ser(pari.subst(F, 'x', sv), 's', TERMS + 2) / 10)
S0 = [[pari.polcoef(sv ** i / (2 * ys), k, 's') for k in range(TERMS)] for i in range(g)]
for name, S in (('rho', Srho), ('W', SW), ('oo', Sinf), ('(0,1)', S0)):
    mv = min(val(S[i][k]) for i in range(g) for k in range(TERMS))
    print('min valuation of the differential coefficients in disk %s: %d' % (name, mv))
    assert mv >= 0


def lamw(S, i, y):      # Weierstrass and oo disks: odd series in the parameter
    return sum(S[i][k] * y ** (2 * k + 1) / (2 * k + 1) for k in range(TERMS))


def lam0(i, s_):        # disk (0,1): parameter s = x
    return sum(S0[i][k] * s_ ** (k + 1) / (k + 1) for k in range(TERMS))


def vext(alpha, d):
    return val(pari.norm(alpha)) / d


def to_qp_poly(P_, wval):
    """polynomial with coefficients rational or POLMOD in w -> rational polynomial congruent to its 3-adic image."""
    cs = []
    for c in pari.Vec(P_):
        c = pari(c)
        if str(pari.type(c)) == 't_POLMOD':
            c = pari.subst(pari.lift(c), 'w', wval)
        else:
            c = c + O
        cs.append(pari.truncate(c))
    return pari.Pol(cs, 'x')


def integral(D, wval=None):
    a, b = D
    if wval is not None:
        a, b = to_qp_poly(a, wval), to_qp_poly(b, wval)
    tot = [pari(0)] * g
    n1 = n2 = 0
    fa = pari.factorpadic(a, p, PREC)
    for h, e in zip(fa[0], fa[1]):
        e = int(e)
        d = int(pari.poldegree(h))
        xr = pari.Mod(X, h)
        yr = pari.subst(b, 'x', xr)
        if vext(xr, d) < 0:
            S, par, kind = Sinf, xr ** g / yr, 'w'
        elif vext(xr - 2, d) > 0:
            S, par, kind = Srho, yr, 'w'
        elif vext(xr + 2, d) > 0:
            S, par, kind = SW, yr, 'w'
        elif vext(xr, d) > 0:
            if vext(yr - y0, d) > 0:
                sg = 1
                n1 += e * d
            elif vext(yr + y0, d) > 0:
                sg = -1
                n2 += e * d
            else:
                raise RuntimeError('unexpected y in the disk x = 0')
            kind = '0'
        else:
            raise RuntimeError('point in an unexpected disk')
        for i in range(g):
            vv = lamw(S, i, par) if kind == 'w' else sg * lam0(i, xr)
            vv = pari.trace(vv) if d > 1 else (pari.lift(vv) if str(pari.type(vv)) == 't_POLMOD' else vv)
            tot[i] += e * vv
    return tot, n1 - n2


def teich(A, f=None):
    """Teichmueller lift of an element of Q_3[x]/h with unit reduction: lim A^(3^(f n)), f = 6! (covers residue
    degrees dividing 6)."""
    t = A
    for _ in range(PREC + 5):
        t = t ** 729   # 3^6: residue fields of degree dividing 6
    return t


def integral2(D, wval=None):
    """Like integral(), but points with unit y in any residue disk are integrated from the Teichmueller centre;
    constants cancel in involution pairs, except at the centres (0, +-y0) whose count difference is returned."""
    a, b = D
    if wval is not None:
        a, b = to_qp_poly(a, wval), to_qp_poly(b, wval)
    tot = [pari(0)] * g
    kQ0 = 0
    fa = pari.factorpadic(a, p, PREC)
    for h, e in zip(fa[0], fa[1]):
        e = int(e)
        d = int(pari.poldegree(h))
        xr = pari.Mod(X, h)
        yr = pari.subst(b, 'x', xr)
        if vext(xr, d) < 0:
            for i in range(g):
                vv = lamw(Sinf, i, xr ** g / yr)
                tot[i] += e * (pari.trace(vv) if d > 1 else pari.lift(vv) if str(pari.type(vv)) == 't_POLMOD' else vv)
            continue
        if vext(yr, d) > 0:        # Weierstrass disks
            if vext(xr - 2, d) > 0:
                S = Srho
            elif vext(xr + 2, d) > 0:
                S = SW
            else:
                raise RuntimeError('other Weierstrass disk')
            for i in range(g):
                vv = lamw(S, i, yr)
                tot[i] += e * (pari.trace(vv) if d > 1 else pari.lift(vv) if str(pari.type(vv)) == 't_POLMOD' else vv)
            continue
        # unit y: Teichmueller centre
        if d == 1:
            xh = pari(0) + O if vext(xr, d) > 0 else None
            if xh is None:
                raise RuntimeError('rational point in an F_3-disk other than x = 0')
        xh = teich(xr) if vext(xr, d) == 0 else xr * 0
        u = xr - xh
        assert vext(u, d) > 0
        Fh = pari.subst(F, 'x', xh)
        Y0 = yr
        for _ in range(12):
            Y0 = (Y0 + Fh / Y0) / 2
        assert vext(Y0 * Y0 - Fh, d) >= 30 and vext(Y0 - yr, d) > 0   # close roots of h cost precision
        # power series in t = x - xh with coefficients in Q_3[x]/h, kept as Python lists (no second PARI variable:
        # mixing a t-series with POLMODs in x is unsafe because x has the highest variable priority)
        degF = int(pari.poldegree(F))
        fco = [pari.polcoef(F, kk) for kk in range(degF + 1)]
        gco = []                                  # g_j = (F^(j)/j!)(xh) / F(xh)
        for jj in range(degF + 1):
            cj = sum(pari.binomial(kk, jj) * fco[kk] * xh ** (kk - jj) for kk in range(jj, degF + 1))
            gco.append(cj / Fh)
        # S = G^(-1/2):  n S_n = sum_{k=1}^{min(n, deg)} (alpha k - (n - k)) g_k S_{n-k},  alpha = -1/2
        alpha = pari('-1/2')
        Sco = [pari.Mod(1, h)]
        for nn in range(1, TERMS + 1):
            acc = 0
            for kk in range(1, min(nn, degF) + 1):
                acc = acc + (alpha * kk - (nn - kk)) * gco[kk] * Sco[nn - kk]
            Sco.append(acc / nn)
        for i in range(g):
            # integrand (xh + t)^i S(t) / (2 Y0)
            poly_i = [pari.binomial(i, mm) * xh ** (i - mm) for mm in range(i + 1)]
            coefs = []
            for nn in range(TERMS):
                acc = 0
                for mm in range(min(i, nn) + 1):
                    acc = acc + poly_i[mm] * Sco[nn - mm]
                coefs.append(acc / (2 * Y0))
            vv = sum(coefs[nn] * u ** (nn + 1) / (nn + 1) for nn in range(TERMS))
            tot[i] += e * (pari.trace(vv) if d > 1 else pari.lift(vv) if str(pari.type(vv)) == 't_POLMOD' else vv)
        # bookkeeping of the constants int_oo^Z: pairs (Z, iota Z) cancel; centres (0, +-y0) are counted
        if vext(xr, d) > 0:
            if vext(yr - y0, d) > 0:
                kQ0 += e * d
            elif vext(yr + y0, d) > 0:
                kQ0 -= e * d
        else:
            # pairing check: h mod 3 = (radical)^2 with r distinct residues x_k, and sum_j y_j x_j^m = 0 mod 3 for
            # m < r; by Vandermonde the two points over each x_k then have opposite y (same sign would give 2 y_k != 0)
            hr = pari.Pol([pari.truncate(cf) for cf in pari.Vec(h)], 'x') * pari('Mod(1,3)')
            fr = pari.factor(hr)
            assert all(int(ee) in (2, 4) for ee in fr[1]), 'x residues not paired'   # 2 or 4: the trace test below
            # then forces equally many y = +y_k and y = -y_k over each residue (a - b = 0 mod 3, a + b <= 4)
            r = sum(int(pari.poldegree(ff)) for ff in fr[0])
            for mexp in range(r):
                assert val(pari.trace(yr * xr ** mexp)) >= 1, 'y residues not in involution pairs'
    return tot, kQ0


P = CA.point_div(2, 6)
T = CA.point_div(-2, 0)
D2 = (pari('x^2+x-1'), pari('x+2'))
logP, k = integral(P)
assert k == 0
E = CA.add(CA.add(CA.mul(128, D2, F, g), P, F, g), T, F, g)
logE, k = integral(E)
assert k == 0
logD2 = [(logE[i] - logP[i]) / 128 for i in range(g)]
minors = [val(logP[i] * logD2[j] - logP[j] * logD2[i]) for i in range(g) for j in range(i + 1, g)]
print('log P valuations %s; log D2 valuations %s; min 2x2 minor valuation %d' % ([val(t) for t in logP], [val(t) for t in logD2], min(minors)))
# base integral I0 in the disk (0,1)
w = pari('Mod(w, w^2 - 10)')
Q0 = (X, w * X ** 0)
def cached_mul(n, D, name):
    fn = os.path.join(str(_I16A_ROOT / 'experiments/research-pairing/x7_side_chabauty'), 'cache_%s.txt' % name)   # z49: read X7's caches read-only
    if os.path.exists(fn):
        a_, b_ = open(fn).read().split('\n')[:2]
        return (pari(a_), pari(b_))
    raise RuntimeError('z49 copy: cache missing')
    open(fn, 'w').write(str(Rr[0]) + '\n' + str(Rr[1]) + '\n')
    return Rr


R = cached_mul(512, Q0, 'R512_Q0')
I512, k = integral2(R, wval=y0)
assert k == 0, 'unpaired points'
I0 = [t / 512 for t in I512]
print('I0 = int_oo^{(0, sqrt 10)}: valuations %s (precisions %s)' % ([val(t) for t in I0], [prec(t) for t in I0]))
print('Z49DUMP I0', [str(pari.truncate(t)) for t in I0]); print('Z49DUMP y0', str(pari.truncate(y0))); print('Z49DUMP logP', [str(pari.truncate(t)) for t in logP]); print('Z49DUMP logD2', [str(pari.truncate(t)) for t in logD2])
# consistency of the pair integration: R + T has the same logarithm as R (T is 2-torsion) but another support
RT = CA.add(R, (X + 2, 0 * w), F, g)
IRT, k = integral2(RT, wval=y0)
assert k == 0
dRT = [val(IRT[i] - I512[i]) for i in range(g)]
print('check: integral(512[Q0 - oo] + T) - integral(512[Q0 - oo]) has valuations %s' % dRT)
# cross-check with Q0' = (-3, sqrt(-64079)) in the same disk
y1 = pari.sqrt(pari(-64079) + O)
if int(pari.truncate(y1)) % 3 != 1:
    y1 = -y1
w1 = pari('Mod(w, w^2 + 64079)')
Q1 = (X + 3, w1 * X ** 0)
R1 = cached_mul(512, Q1, 'R512_Q1')
I512b, k = integral2(R1, wval=y1)
assert k == 0
I1 = [t / 512 for t in I512b]
# tiny integral from Q0 to Q1 = lam0(-3); y(-3) must be the branch y1
assert val(pari.subst(pari.truncate(ys), 's', -3) - y1) >= 20
diff = [val(I1[i] - I0[i] - lam0(i, pari(-3) + O)) for i in range(g)]
print('check: I0(Q0\') - I0(Q0) - tiny(Q0 -> Q0\') has valuations %s' % diff)
okcheck = min(diff) >= 20 and min(dRT) >= 20
# Ann: integral vectors c with c.logP = c.logD2 = 0
best = None
for i in range(g):
    for j in range(i + 1, g):
        m = val(logP[i] * logD2[j] - logP[j] * logD2[i])
        if best is None or m < best[0]:
            best = (m, i, j)
m, i0, j0 = best
det = logP[i0] * logD2[j0] - logP[j0] * logD2[i0]
basis = []
for kk in range(g):
    if kk in (i0, j0):
        continue
    # solve c_i0, c_j0 with c_kk = 1: logP[i0] c_i0 + logP[j0] c_j0 = -logP[kk], same for logD2
    ci = (-logP[kk] * logD2[j0] + logD2[kk] * logP[j0]) / det
    cj = (-logD2[kk] * logP[i0] + logP[kk] * logD2[i0]) / det
    c = [pari(0)] * g
    c[kk] = pari(1)
    c[i0] = ci
    c[j0] = cj
    mv = min(val(t) for t in c)
    c = [t / pari(3) ** mv for t in c]
    basis.append(c)
for c in basis:
    assert val(sum(c[t] * logP[t] for t in range(g))) >= 60 and val(sum(c[t] * logD2[t] for t in range(g))) >= 60
print('Ann: %d integral vectors (primitive), all killing log P and log D2 to precision' % len(basis))


def choose(func, label):
    import itertools
    for coeffs in itertools.product(range(3), repeat=len(basis)):
        if not any(coeffs):
            continue
        c = [sum(cf * bv[t] for cf, bv in zip(coeffs, basis)) for t in range(g)]
        if min(val(t) for t in c) == 0 and val(func(c)) == 0:
            return c
    raise RuntimeError('no suitable differential for ' + label)


def strassmann_odd(S, c, label):
    vals = [val(sum(c[i] * S[i][k] for i in range(g)) * pari(9) ** k / (2 * k + 1)) for k in range(TERMS)]
    mm = min(vals)
    N = max(k for k in range(TERMS) if vals[k] == mm)
    print('   %s: valuations (k = 0..8) %s, min %d, N = %d' % (label, vals[:9], mm, N))
    return N, mm


ok = okcheck
c = choose(lambda c: sum(c[i] * Sinf[i][0] for i in range(g)), 'oo')
N, mm = strassmann_odd(Sinf, c, 'disk oo')
ok &= (N == 0 and mm < 2 * TERMS - 10)
c = choose(lambda c: sum(c[i] * SW[i][0] for i in range(g)), 'W')
N, mm = strassmann_odd(SW, c, 'disk W = (-2,0)')
ok &= (N == 0 and mm < 2 * TERMS - 10)
c = choose(lambda c: sum(c[i] * Srho[i][1] for i in range(g)), 'rho')
N, mm = strassmann_odd(Srho, c, 'disk (rho,0)')
ok &= (N == 1 and mm < 2 * TERMS - 10)
print('   check: lambda_c(6) in the disk (rho,0) has valuation %d' % val(sum(c[i] * lamw(Srho, i, pari(6)) for i in range(g))))
# disk (0,1): g(sigma) = c.I0 + sum_k (c.S0[k]) (3 sigma)^{k+1}/(k+1); N = 0 needs c.I0 a unit
import itertools
bestN = None
for coeffs in itertools.product(range(3), repeat=len(basis)):
    if not any(coeffs):
        continue
    c = [sum(cf * bv[t] for cf, bv in zip(coeffs, basis)) for t in range(g)]
    if min(val(t) for t in c) != 0:
        continue
    vals = [val(sum(c[i] * I0[i] for i in range(g)))] + [val(sum(c[i] * S0[i][k] for i in range(g)) * pari(3) ** (k + 1) / (k + 1)) for k in range(TERMS)]
    mm = min(vals)
    N = max(k for k in range(len(vals)) if vals[k] == mm)
    if bestN is None or N < bestN[0]:
        bestN = (N, vals[:9], mm, coeffs)
    if N == 0:
        break
N, vals9, mm, coeffs = bestN
print('   disk (0,1): best c = %s: valuations (constant, then sigma^1..sigma^8) %s, min %d, N = %d' % (coeffs, vals9, mm, N))
ok &= (N == 0 and mm < 100)
print('   disk (0,2): image of the disk (0,1) under the involution (no rational point either)')
print('RESULT:', 'C(Q) = {oo, (-2,0), (2,6), (2,-6)}' if ok else 'not decided')
print('# end')
