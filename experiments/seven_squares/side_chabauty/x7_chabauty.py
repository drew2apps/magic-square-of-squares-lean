"""Written by an AI model (X7), not read by a person.

Chabauty-Coleman at p = 3 for C: y^2 = F(x) = (x + 2) Dt(x), Dt = V_5^2 + V_5 V_4 + 1 (genus 5), the quotient
2(1+c)D(c) (c = x/2) of the remaining family (K, m) = (5, 4), e1 = e3 = +1.  Inputs: rank J(Q) = 1
(x7_descent_run.txt: rank <= 1, bnfcertify; x7_torsion.txt: [(2,6) - oo] has infinite order).
C(F_3) = {oo, (1, 0), (2, 0)} (3 is a prime of good reduction: 3 does not divide disc F = -29*4127*80317).
Basis of differentials w_i = x^i dx / (2y), i = 0..4.  All integrals are tiny:
  * disk of (2, 0): contains the 3-adic Weierstrass point (rho, 0), rho = 2 mod 3, and P+- = (2, +-6).
    int_oo^{(rho,0)} = 0 (2[(rho,0) - oo] = div(x - rho)), so v_i := int_oo^{P+} w_i = lambda_i^rho(6), where
    lambda^r(y) = int_{(r,0)}^{(x(y),y)} w (parameter y, x(y) = r + z(y^2), F(r + z) = y^2).
  * disk of (1, 0): the rational Weierstrass point W = (-2, 0); lambda^{-2}(y), y in 3Z_3.
  * disk of oo: parameter t = x^5/y, t in 3Z_3; lambda^oo(t) = int_oo w.
Annihilator Ann = {c : sum c_i v_i = 0} (dim 4).  For each disk a c in Ann (Z_3-integral) is chosen and Strassmann's
theorem is applied to lambda_c / param as a power series in sigma (param^2 = 9 sigma, sigma in Z_3): the number of
zeros is at most the largest index N with minimal valuation.  Expected: N = 0 in the disks of oo and W (only the
centre), N = 1 in the disk of (2, 0) (s = 36, i.e. P+-).  Then C(Q) = {oo, W, P+, P-}.
3-adic numbers are PARI t_PADIC (precision tracked by PARI); series to y^(2*TERMS+1).
Usage: python3 -I x7_chabauty.py > x7_chabauty.txt
"""
import sys
sys.dont_write_bytecode = True
import cypari2
pari = cypari2.Pari()
pari.allocatemem(2 * 10 ** 9)
p = 3
PREC = 120
TERMS = 50
print('# Written by an AI model (X7), not read by a person.')
x = pari('x')
V = lambda n: pari('2*polchebyshev(%d,1,x/2)' % n)
Dt = V(5) ** 2 + V(5) * V(4) + 1
F = (x + 2) * Dt
g = 5
assert int(pari.poldisc(F)) % p != 0
O = pari('O(%d^%d)' % (p, PREC))


def padic(a):
    return pari(a) + O


def val(a):
    """3-adic valuation; for an inexact zero O(3^k) the absolute precision k is returned (never more)."""
    a = pari(a)
    if a == 0:
        return prec(a)
    return int(pari.valuation(a, p))


def prec(a):
    r = pari.padicprec(pari(a), p)
    return 10 ** 6 if str(pari.type(r)) == 't_INFINITY' else int(r)


# points mod 3
pts3 = [(xx, yy) for xx in range(3) for yy in range(3) if (yy * yy - int(pari.subst(F, 'x', xx))) % 3 == 0]
print('affine points of C mod 3:', pts3, '(plus oo)')


def weierstrass_series(r):
    """Coefficients (as lists over k) of w_i = sum_k W[i][k] y^{2k} dy in the disk of (r, 0)."""
    z = pari('z')
    G = pari.subst(F, 'x', r + z)              # polynomial in z, G(0) = F(r) = 0 (to precision)
    assert val(pari.polcoef(G, 0, 'z')) >= PREC - 5
    G = sum(pari.polcoef(G, j, 'z') * z ** j for j in range(1, int(pari.poldegree(G, 'z')) + 1))
    Gs = pari.Ser(G, 'z', TERMS + 2)
    zs = pari.serreverse(Gs)                     # z as a series in s (variable z)
    zs = pari.subst(zs, 'z', pari('s'))
    xs = r + zs
    dz = pari.deriv(zs, 's')
    out = []
    for i in range(g):
        wi = xs ** i * dz                         # w_i = x^i z'(s) dy, s = y^2
        out.append([pari.polcoef(wi, k, 's') for k in range(TERMS)])
    return out


def infinity_series():
    u = pari('u')
    # t^2 = x^10/F(x) = u / sum f_k u^k
    Fr = pari.subst(pari.polrecip(F), 'x', u)
    H = u / pari.Ser(Fr, 'u', TERMS + 3)
    U = pari.serreverse(H)                        # u as a series in S = t^2 (variable u)
    U = pari.subst(U, 'u', pari('S'))
    dU = pari.deriv(U, 'S')
    out = []
    for i in range(g):
        wi = -pari('S') * U ** (3 - i) * dU       # w_i = -S U^{3-i} U'(S) dt
        out.append([pari.polcoef(wi, k, 'S') for k in range(TERMS)])
    return out


def lam(coeffs, c, y):
    """lambda_c(y) = sum_k (sum_i c_i coeffs[i][k]) y^{2k+1}/(2k+1)."""
    tot = pari(0)
    for k in range(TERMS):
        Wk = sum(c[i] * coeffs[i][k] for i in range(g))
        tot += Wk * pari(y) ** (2 * k + 1) / (2 * k + 1)
    return tot


def strassmann(coeffs, c, label):
    """mu(9 sigma) = sum_k W_k 9^k sigma^k/(2k+1); returns (N, valuations)."""
    vals = []
    for k in range(TERMS):
        Wk = sum(c[i] * coeffs[i][k] for i in range(g))
        vals.append(val(Wk * pari(9) ** k / (2 * k + 1)))
    m = min(vals)
    N = max(k for k in range(TERMS) if vals[k] == m)
    # the tail beyond TERMS: coefficients are 3-integral up to 1/(2k+1); 9^k/(2k+1) has valuation >= 2k - log_3(2k+1)
    tail_ok = all(2 * k - len(pari.digits(2 * k + 1, 3)) + 1 > m for k in range(TERMS, 4 * TERMS)) and 2 * TERMS - 6 > m
    precs = []
    for k in range(9):
        Wk = sum(c[i] * coeffs[i][k] for i in range(g))
        precs.append(prec(Wk * pari(9) ** k / (2 * k + 1)))
    assert all(pr > vv for pr, vv in zip(precs, vals[:9])), 'precision too low'
    print('   %s: valuations of the sigma-coefficients (k = 0..8): %s (absolute precisions %s); min %d, '
          'Strassmann N = %d ; tail bound ok: %s' % (label, vals[:9], precs, m, N, tail_ok))
    return N, tail_ok


# rho: the 3-adic root of F with rho = 2 mod 3
roots = pari.polrootspadic(F, p, PREC)
rho = [r for r in roots if int(pari.truncate(r)) % 3 == 2]
assert len(rho) == 1
rho = rho[0]
print('rho = %s' % str(pari.truncate(rho) % 3 ** 12), '(mod 3^12)')
Srho = weierstrass_series(rho)
SW = weierstrass_series(padic(-2))
Sinf = infinity_series()
# integrality of the series coefficients (needed for the tail bound): W[i][k] in Z_3 for the Weierstrass disks,
# in Z_3 for oo (coefficients in Z[1/2])
for name, S in (('rho', Srho), ('W', SW), ('oo', Sinf)):
    mv = min(val(S[i][k]) for i in range(g) for k in range(TERMS))
    print('min valuation of the differential coefficients in disk %s: %d' % (name, mv))
    assert mv >= 0
v = [lam(Srho, [1 if j == i else 0 for j in range(g)], 6) for i in range(g)]
mv = min(val(t) for t in v)
print('v = int_oo^{(2,6)} w_i  (valuations):', [val(t) for t in v], '(absolute precisions:', [prec(t) for t in v], ')')
vp = [t / pari(3) ** mv for t in v]
j0 = next(i for i in range(g) if val(vp[i]) == 0)
basis = []
for k in range(g):
    if k != j0:
        c = [pari(0)] * g
        c[k] = pari(1)
        c[j0] = -vp[k] / vp[j0]
        basis.append(c)
for c in basis:
    assert val(sum(c[i] * v[i] for i in range(g))) >= PREC - 20
print('Ann: %d integral basis vectors, all with sum c_i v_i = 0 (to precision)' % len(basis))


def choose(func, label):
    """c in Ann (Z_3-combination of the basis) with func(c) a unit."""
    for c in basis:
        if val(func(c)) == 0:
            return c
    for a in range(3):
        for b in range(3):
            for e in range(3):
                c = [sum(w * bv[i] for w, bv in zip((1, a, b, e), basis)) for i in range(g)]
                if val(func(c)) == 0:
                    return c
    raise RuntimeError('no suitable differential for ' + label)


ok = True
# disk of oo: need N = 0 (centre coefficient = -c_4 a unit)
c = choose(lambda c: Sinf[4][0] * c[4] + sum(c[i] * Sinf[i][0] for i in range(4)), 'oo')
N, t = strassmann(Sinf, c, 'disk of oo (parameter t = x^5/y, t^2 = 9 sigma)')
ok &= (N == 0 and t)
# disk of W = (-2, 0): need N = 0
c = choose(lambda c: sum(c[i] * SW[i][0] for i in range(g)), 'W')
N, t = strassmann(SW, c, 'disk of W = (-2,0) (parameter y)')
ok &= (N == 0 and t)
# disk of (2, 0): need N = 1 (zero at s = 36 <-> P+-); choose W_1 a unit
c = choose(lambda c: sum(c[i] * Srho[i][1] for i in range(g)), 'rho')
N, t = strassmann(Srho, c, 'disk of (rho,0) (parameter y)')
ok &= (N == 1 and t)
chk = lam(Srho, c, 6)
print('   check: lambda_c(6) has valuation %d (should be ~ precision)' % val(chk))
print('RESULT: C(Q) = {oo, (-2,0), (2,6), (2,-6)}' if ok else 'RESULT: not decided by this choice')
print('# end')
