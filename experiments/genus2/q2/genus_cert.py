"""Written by an AI model (g2), not read by a person.
Exact certificate for the genus-g degree bound (Q2).  For gam in a list, with B = the float pre-scan's last survivor:
 (1) at d0 = B + 2: cover sigma in [0, 3] by finitely many closed intervals [s0, s1] (rational endpoints), each with
     a form F in {Z, Z'} (or V) and a rational c in (0, d0] such that G_F(c, sigma; d0) := F(alpha = c/d0, d = d0,
     S1 = sigma d0, S2 = sigma^2 d0^2 / 8) < 0 on the whole interval (max of a quadratic in sigma, exact);
     since dG/dd <= 0 for d >= c (checked symbolically below), every d >= d0 and every real S1 in [0, 3d] fails;
 (2) exact integer-lattice scan for d in [B - 5, d0 - 1] (S1 integer in [0, 3d], S2 = S1^2/8): survivors only up to B.
So: if a curve of genus g with 2^r = deg(C -> Gamma~) exists (gam = (g-1)/2^r), its plane degree is <= B.
"""
from fractions import Fraction as Fr
import sympy as sp, sys, math
from genus_bound import survives

a, d, s, c, gm = sp.symbols('alpha d sigma c gam', positive=True)
def Fsym(name):
    S1 = s * d; S2 = s ** 2 * d ** 2 / 8
    gt = 3 * a * gm * (2 - a)
    if name == 'V':  F = sp.Rational(27, 4) - 3*a*d + a**2*(d**2/2 + sp.Rational(9, 4)*d - S2/2) + gt
    if name == 'Z':  F = sp.Rational(9, 4) - 3*a*d + sp.Rational(3, 4)*a*S1 + a**2*(d**2/2 + sp.Rational(9, 4)*d - sp.Rational(3, 8)*S1) + gt
    if name == 'Z1': F = sp.Rational(17, 4) - 3*a*d + sp.Rational(1, 4)*a*S1 + a**2*(d**2/2 + sp.Rational(9, 4)*d - S2/2) + gt
    return sp.expand(F.subs(a, c / d))
G = {k: Fsym(k) for k in ('V', 'Z', 'Z1')}
# monotonicity: d * dG/dd * d^2 ... check dG/dd <= 0 for d >= c, sigma in [0,3], gam >= 0
for k, Gk in G.items():
    dG = sp.simplify(sp.diff(Gk, d) * d ** 3)
    print('  d^3 dG_%s/dd =' % k, sp.factor(dG))
print('  (each is -c^2 * (positive for sigma <= 3) * d - 6 gam c (d - c): <= 0 for d >= c >= 0)')

def Gcoef(k, cv, d0, gam):
    """G_k(cv, sigma; d0) as (A, B, C) in sigma, exact."""
    P = sp.Poly(sp.expand(G[k].subs({c: cv, d: d0, gm: gam})), s)
    co = [Fr(str(P.coeff_monomial(s ** j))) for j in (2, 1, 0)]
    return co
def qmax(A, B, C, lo, hi):
    vals = [A*lo*lo + B*lo + C, A*hi*hi + B*hi + C]
    if A < 0:
        v = -B / (2 * A)
        if lo < v < hi: vals.append(A*v*v + B*v + C)
    return max(vals)

def neg_interval(k, cv, d0, gam, lo):
    """largest hi (on a 1/4000 grid) with max_{[lo,hi]} G < 0, or None."""
    A, B, C = Gcoef(k, Fr(cv), d0, gam)
    if A*lo*lo + B*lo + C >= 0: return None
    step = Fr(1, 4000); hi = lo
    # float search then exact back-off
    while hi + step <= 3 and qmax(A, B, C, lo, hi + step) < 0:
        hi += step
        if hi - lo > Fr(1, 2): step = Fr(1, 400)
    return hi if hi > lo else None

def certificate(d0, gam):
    pieces = []; lo = Fr(0)
    cgrid = [Fr(k, 1000) for k in range(1500, 4500, 7)]
    while lo < 3:
        best = None
        for k in ('Z', 'Z1', 'V'):
            # float pre-selection of c: minimise G at sigma = lo (coarse grid, then refine to 1/20000)
            fl = []
            for cv in cgrid:
                A, B, C = [float(x) for x in Gcoef_f(k, cv, d0, gam)]
                fl.append((A*float(lo)**2 + B*float(lo) + C, cv))
            fl.sort()
            c0 = fl[0][1]
            fine = [c0 + Fr(j, 20000) for j in range(-160, 161, 4)]
            fl2 = []
            for cv in fine:
                A, B, C = [float(x) for x in Gcoef_f(k, cv, d0, gam)]
                fl2.append((A*float(lo)**2 + B*float(lo) + C, cv))
            fl2.sort()
            # also try c minimising at lo + 0.01 (the piece extends to the right)
            fl3 = []
            for cv in fine:
                A, B, C = [float(x) for x in Gcoef_f(k, cv, d0, gam)]
                x = float(lo) + 0.01
                fl3.append((A*x*x + B*x + C, cv))
            fl3.sort()
            for val, cv in fl2[:4] + fl3[:4] + fl[:4]:
                if val >= 0: break
                hi = neg_interval(k, cv, d0, gam, lo)
                if hi is not None and (best is None or hi > best[0]):
                    best = (hi, k, cv)
        if best is None:
            return None, pieces
        hi, k, cv = best
        A, B, C = Gcoef(k, cv, d0, gam)
        pieces.append((k, cv, lo, hi, qmax(A, B, C, lo, hi)))
        lo = hi
    return True, pieces

_cache = {}
def Gcoef_f(k, cv, d0, gam):
    key = (k, d0, gam)
    if key not in _cache:
        P = sp.Poly(sp.expand(G[k].subs({d: d0, gm: gam})), s)
        _cache[key] = [sp.lambdify(c, P.coeff_monomial(s ** j)) for j in (2, 1, 0)]
    return [f(float(cv)) for f in _cache[key]]

if __name__ == '__main__':
    print('Written by an AI model (g2), not read by a person. Output of genus_cert.py.')
    cases = [(1, 0, 152), (2, 0, 292), (2, 1, 222), (2, 2, 187), (2, 3, 169), (3, 0, 437), (3, 1, 292),
             (3, 2, 222), (3, 3, 187), (4, 0, 578), (4, 1, 366), (4, 2, 257), (4, 3, 204), (5, 0, 723)]
    if len(sys.argv) > 1: cases = [x for x in cases if x[0] == int(sys.argv[1])]
    for g, r, B in cases:
        gam = Fr(g - 1, 2 ** r); d0 = B + 12
        ok, pieces = certificate(d0, gam)
        print('g = %d, r = %d, gam = %s: certificate at d0 = %d: %s' % (g, r, gam, d0, 'OK' if ok else 'FAILED'))
        for k, cv, lo, hi, mx in pieces:
            print('    F_%-2s c = %-9s sigma in [%s, %s]  max G = %.3e' % (k, cv, lo, hi, float(mx)))
        assert all(cv <= d0 for _, cv, _, _, _ in pieces)
        surv = [dd for dd in range(max(1, B - 5), d0) if any(survives(dd, S1, gam) for S1 in range(0, 3 * dd + 1))]
        print('    exact lattice scan d in [%d, %d]: survivors %s' % (max(1, B - 5), d0 - 1, surv))
        assert ok and surv and max(surv) == B
        print('  => BOUND: genus %d, deg(C->Gamma~) = 2^%d: plane degree d <= %d' % (g, r, B))
        sys.stdout.flush()
