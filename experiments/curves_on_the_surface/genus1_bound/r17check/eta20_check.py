# Written by an AI model (agent G1C), not read by a person.
#
# Independent check (own code, own criterion) of the regularity of the round-17 tensor eta_20
# (untrusted file new20_exact.json, read-only, only its integer data is used) along cell lines and
# at nodes of V~.  No code of the round-17 folders is imported or copied.
#
# Conventions of the data (stated in the JSON note): eta = sum_k A_k(x,y) dx^k dy^(m-k) / Den^(m/2),
# Den = (x^3-x)(y^3-y)((x+y)^3-4(x+y)), x = (E-alpha)/beta, y = (E+alpha)/beta, m = 20.
# The nine cell lines E + i alpha + j beta are x = c, y = c (c = -1,0,1) and z = x+y = c (c = -2,0,2).
#
# Criterion used (derived in G1C.md section 10 from first principles):
#  (L) along a cell line f = 0, with any transversal s: V is locally w^2 = f, df = 2w dw, so the
#      coefficient of df^K ds^(m-K) may have a pole of order at most floor(K/2) along f = 0.
#  (N) at a triple point p with lines f1, f2, f3 = f1 + f2 the local cover is w_i^2 = f_i, a quadric cone,
#      parametrised by xi in C^2 through f1 = ((xi1^2 - xi2^2)/2)^2, f2 = (xi1 xi2)^2, f3 = ((xi1^2+xi2^2)/2)^2.
#      The pull-back T of the tensor is regular on V~ near the node iff (a) T is a polynomial tensor in
#      (xi, dxi) (Hartogs on C^2 minus 0, etale over the cone minus its vertex) and (b) it extends over the
#      exceptional curve of the minimal resolution.  (b) is checked twice: (b1) the weight-nu part
#      (coefficients homogeneous of degree nu in xi) is divisible by theta^((m-nu)/2), theta = xi1 dxi2 -
#      xi2 dxi1, for nu < m; (b2) direct substitution into the two charts of the resolution
#      (xi1 = v, xi2 = u v, resolution coordinates s = v^2, u: dxi1 = ds/(2v), dxi2 = u ds/(2v) + v du) and the
#      requirement that no negative power of v appears; and the same with xi1, xi2 exchanged.
#
# Controls: omega_4 (M3 section 10.4, regular on V~) must pass; omega_3 at the triple point E = 0,
# alpha = beta, i.e. (x,y) = (-1,1), where it has a simple pole along the exceptional curves (M3 10.4), must
# FAIL (b) while passing (a); a perturbed eta_20 must fail.
#
# Usage: python3 -I eta20_check.py /path/to/new20_exact.json  > eta20_check.txt

import json, sys, time
from math import comb
from fractions import Fraction
from sympy.polys.rings import ring
from sympy import QQ, symbols, together, fraction, Poly, sqrt, Rational, expand, diff, cancel, factor_list
from sympy.polys.polyerrors import ExactQuotientFailed

T0 = time.time()

def load(path):
    txt = open(path).read().split('\n', 1)[1]
    d = json.loads(txt)
    out = {}
    for key in ('eta20', 'row1'):
        out[key] = [{tuple(map(int, s.split(','))): int(c) for s, c in d[key][str(k)].items()} for k in range(21)]
    return out

# ---------------------------------------------------------------- integer polynomial helpers (dicts)

def ord_shift_x(P, c, need):
    """smallest j < need with nonzero coefficient of t^j in P(c+t, y), or None if all j < need vanish."""
    for j in range(need):
        acc = {}
        for (a, b), v in P.items():
            if a >= j:
                acc[b] = acc.get(b, 0) + v * comb(a, j) * c ** (a - j)
        if any(acc.values()):
            return j
    return None

def swap(P):
    return {(b, a): v for (a, b), v in P.items()}

def ord_shift_z(P, c, need):
    """P(x,y): order along x + y = c, via y = c - x + t; returns smallest violating j < need or None."""
    # y^b = (c - x + t)^b = sum_j C(b,j) t^j (c - x)^(b-j)
    for j in range(need):
        acc = {}
        for (a, b), v in P.items():
            if b < j:
                continue
            w = v * comb(b, j)
            n = b - j
            # (c - x)^n = sum_i C(n,i) c^(n-i) (-x)^i
            for i in range(n + 1):
                acc[a + i] = acc.get(a + i, 0) + w * comb(n, i) * c ** (n - i) * (-1) ** i
        if any(acc.values()):
            return j
    return None

def B_of(A, m):
    """coefficients of dz^K dx^(m-K) where dy = dz - dx."""
    B = [dict() for _ in range(m + 1)]
    for k in range(m + 1):
        for K in range(m - k + 1):
            f = comb(m - k, K) * (-1) ** (m - k - K)
            for mon, v in A[k].items():
                B[K][mon] = B[K].get(mon, 0) + f * v
    return B

def line_checks(A, m, label):
    P = m // 2   # pole order of Den^(m/2) along each cell line
    res = []
    for c in (-1, 0, 1):
        bad = []
        for k in range(m + 1):
            need = P - k // 2
            j = ord_shift_x(A[k], c, need)
            if j is not None:
                bad.append((k, j, need))
        res.append(('x = %d' % c, bad))
        bad = []
        for k in range(m + 1):
            need = P - (m - k) // 2
            j = ord_shift_x(swap(A[k]), c, need)
            if j is not None:
                bad.append((k, j, need))
        res.append(('y = %d' % c, bad))
    B = B_of(A, m)
    for c in (-2, 0, 2):
        bad = []
        for K in range(m + 1):
            need = P - K // 2
            j = ord_shift_z(B[K], c, need)
            if j is not None:
                bad.append((K, j, need))
        res.append(('x+y = %d' % c, bad))
    for name, bad in res:
        print('  [%s] line %-9s %s' % (label, name, 'OK' if not bad else 'FAIL (K, order, needed) %s' % bad[:4]))
    return all(not bad for _, bad in res)

# ---------------------------------------------------------------- node check

Rx, x1, x2, e1, e2 = ring('x1 x2 e1 e2', QQ)
Rc, v, u, S, W = ring('v u S W', QQ)
Xi = (x1**2 - x2**2)**2 / 4
Yi = x1**2 * x2**2
dXi = (x1**2 - x2**2) * (x1 * e1 - x2 * e2)
dYi = 2 * x1 * x2 * (x2 * e1 + x1 * e2)
theta = x1 * e2 - x2 * e1
DPOW = {}

def series_inv_pow(U, n, deg):
    """U: dict (i,j)->Fraction with U(0,0) != 0; returns U^(-n) truncated to total degree <= deg."""
    u0 = U[(0, 0)]
    # V = U/u0 = 1 + h ; V^(-n) = sum_r C(-n, r) h^r
    h = {k: Fraction(val) / u0 for k, val in U.items() if k != (0, 0)}
    def mul(Pd, Qd):
        out = {}
        for (a, b), p in Pd.items():
            for (c, d), q in Qd.items():
                if a + b + c + d <= deg:
                    out[(a + c, b + d)] = out.get((a + c, b + d), 0) + p * q
        return out
    res = {(0, 0): Fraction(1)}
    hp = {(0, 0): Fraction(1)}
    for r in range(1, deg + 1):
        hp = mul(hp, h)
        coef = Fraction(1)
        for t in range(r):
            coef *= Fraction(-n - t, t + 1)
        for k2, val in hp.items():
            res[k2] = res.get(k2, 0) + coef * val
    s = Fraction(1) / (Fraction(u0) ** n)
    return {k2: val * s for k2, val in res.items()}

def poly_from_roots_shift(fac, x0, y0):
    """product of linear forms (a x + b y + c) evaluated at x = x0+X, y = y0+Y, as dict."""
    P = {(0, 0): Fraction(1)}
    for (a, b, c) in fac:
        const = a * x0 + b * y0 + c
        L = {(0, 0): Fraction(const), (1, 0): Fraction(a), (0, 1): Fraction(b)}
        L = {k2: val for k2, val in L.items() if val != 0}
        out = {}
        for k1, p in P.items():
            for k2, q in L.items():
                kk = (k1[0] + k2[0], k1[1] + k2[1])
                out[kk] = out.get(kk, 0) + p * q
        P = out
    return P

def taylor_shift(Pd, x0, y0, deg):
    """P(x0+X, y0+Y) truncated at total degree <= deg; Pd dict with int/Fraction coefficients."""
    out = {}
    for (a, b), val in Pd.items():
        for i in range(min(a, deg) + 1):
            ci = comb(a, i) * x0 ** (a - i)
            if ci == 0:
                continue
            for j in range(min(b, deg - i) + 1):
                cj = comb(b, j) * y0 ** (b - j)
                if cj == 0:
                    continue
                out[(i, j)] = out.get((i, j), 0) + val * ci * cj
    return {k2: val for k2, val in out.items() if val != 0}

def mul_trunc(Pd, Qd, deg):
    out = {}
    for (a, b), p in Pd.items():
        for (c, d), q in Qd.items():
            if a + b + c + d <= deg:
                out[(a + c, b + d)] = out.get((a + c, b + d), 0) + p * q
    return out

def chart_minpow(T, m):
    """direct substitution into both resolution charts; returns min power of v after dividing by (2v)^m."""
    best = None
    pw = {}
    for swapped in (False, True):
        tot = Rc(0)
        for mon, c in T.terms():
            i, j, a, b = mon
            if swapped:
                i, j, a, b = j, i, b, a
            key = b
            if key not in pw:
                pw[key] = (u * S + 2 * v**2 * W) ** b
            tot += Rc(c) * v**(i + j) * u**j * S**a * pw[key]
        if tot == 0:
            continue
        mv = min(mon[0] for mon in tot.monoms())
        val = mv - m
        best = val if best is None else min(best, val)
    return best

def node_check(A, m, lines_through, other_lines, x0, y0, poles, label, dmax=None):
    """A: list of dicts (polynomial numerators A_k), tensor = sum A_k dx^k dy^(m-k) / prod lines^poles.
    lines_through: [(a,b,c)] for f1, f2, f3 (with f3 = f1 + f2 after the shift), poles: dict line->exponent.
    Returns (holomorphic, regular)."""
    # local factor Q: f1^p1 f2^p2 f3^p3 ; unit U = product of other lines^poles
    p1, p2, p3 = [poles[l] for l in lines_through]
    Ufac = []
    for l in other_lines:
        Ufac += [l] * poles[l]
    U = poly_from_roots_shift(Ufac, x0, y0)
    if dmax is None:
        dmax = m - 1 + (p1 + p2 + p3) - (3 * m) // 4 - 1  # generous; refined below
    # nu = 4D + 3m - 4(p1+p2+p3); need nu < m  <=>  D < (4(p1+p2+p3) - 2m)/4
    Dlim = (4 * (p1 + p2 + p3) - 2 * m) // 4 + 1
    Dtop = max(Dlim, 0)
    Uinv = series_inv_pow(U, 1, Dtop)
    S_k = []
    mind = None
    for k in range(m + 1):
        sh = taylor_shift(A[k], x0, y0, Dtop)
        sk = mul_trunc(sh, Uinv, Dtop)
        sk = {kk: val for kk, val in sk.items() if val != 0}
        S_k.append(sk)
        if sk:
            md = min(a + b for a, b in sk)
            mind = md if mind is None else min(mind, md)
    Qloc = Xi**p1 * Yi**p2 * (Xi + Yi)**p3
    holo, reg = True, True
    Xp = {0: Rx(1)}; Yp = {0: Rx(1)}
    def Xpow(a):
        if a not in Xp: Xp[a] = Xi**a
        return Xp[a]
    def Ypow(b):
        if b not in Yp: Yp[b] = Yi**b
        return Yp[b]
    dpow = DPOW.setdefault(m, {})
    report = []
    for D in range(0, Dtop + 1):
        nu = 4 * D + 3 * m - 4 * (p1 + p2 + p3)
        if nu >= m:
            break
        N = Rx(0)
        for k in range(m + 1):
            part = [(mon, val) for mon, val in S_k[k].items() if mon[0] + mon[1] == D]
            if not part:
                continue
            s = Rx(0)
            for (a, b), val in part:
                s += Rx(QQ(val.numerator, val.denominator) if isinstance(val, Fraction) else val) * Xpow(a) * Ypow(b)
            if k not in dpow:
                dpow[k] = dXi**k * dYi**(m - k)
            N += s * dpow[k]
        if N == 0:
            continue
        if nu < 0:
            holo = False
            report.append('D=%d nu=%d: nonzero part of negative weight (pole)' % (D, nu))
            continue
        try:
            T = N.exquo(Qloc)
        except ExactQuotientFailed:
            holo = False
            report.append('D=%d nu=%d: not divisible by the local line factors (pole along a line)' % (D, nu))
            continue
        r = (m - nu) // 2
        try:
            T.exquo(theta**r)
            th = True
        except ExactQuotientFailed:
            th = False
        cm = chart_minpow(T, m)
        reg_here = th and (cm >= 0)
        if th != (cm >= 0):
            report.append('D=%d: the two node criteria DISAGREE (theta %s, chart min power %s)' % (D, th, cm))
        reg = reg and reg_here
        report.append('D=%d nu=%d terms=%d: theta^%d divides: %s; chart min v-power (>=0 needed): %s' % (D, nu, len(T.terms()), r, th, cm))
    print('  [%s] node over (x,y)=(%s,%s): min local degree %s; %s' % (label, x0, y0, mind, '; '.join(report) if report else 'all weights >= m (nothing to check)'))
    print('  [%s]   holomorphic on C^2_xi (low weights): %s ; regular on V~ near the node: %s' % (label, holo, holo and reg))
    return holo, holo and reg

# lines as (a, b, c): a x + b y + c
LX = {c: (1, 0, -c) for c in (-1, 0, 1)}
LY = {c: (0, 1, -c) for c in (-1, 0, 1)}
LZ = {c: (1, 1, -c) for c in (-2, 0, 2)}
ALL = [LX[c] for c in (-1, 0, 1)] + [LY[c] for c in (-1, 0, 1)] + [LZ[c] for c in (-2, 0, 2)]

def node(A, m, x0, y0, poles, label):
    thr = [LX[x0], LY[y0], LZ[x0 + y0]]
    others = [l for l in poles if l not in thr]
    return node_check(A, m, thr, others, x0, y0, poles, label)

# ---------------------------------------------------------------- the controls omega_4, omega_3

def tensor_from_E1chart(numer, extra_den, m):
    """numer: sympy expression in a, b, da, db (homogeneous of degree m in da, db) divided by extra_den(a,b).
    Returns (A list of dicts, poles dict) with tensor = sum A_k dx^k dy^(m-k) / prod lines^poles."""
    X, Y, dX, dY, a, b, da, db = symbols('X Y dX dY a b da db')
    # a = alpha/E, b = beta/E ; x = (E - alpha)/beta = (1 - a)/b, y = (1 + a)/b  =>  b = 2/(x+y), a = (y-x)/(x+y)
    asub = (Y - X) / (X + Y)
    bsub = 2 / (X + Y)
    dasub = diff(asub, X) * dX + diff(asub, Y) * dY
    dbsub = diff(bsub, X) * dX + diff(bsub, Y) * dY
    expr = (numer / extra_den).subs({a: asub, b: bsub, da: dasub, db: dbsub}, simultaneous=True)
    expr = together(expand(expr))
    nu_, de_ = fraction(expr)
    # write de_ as constant * product of linear forms in X, Y
    c0, facs = factor_list(de_, X, Y)
    poles = {}
    for f, e in facs:
        pf = Poly(f, X, Y)
        cx, cy, cc = pf.coeff_monomial(X), pf.coeff_monomial(Y), pf.coeff_monomial(1)
        assert pf.total_degree() == 1, f
        # normalise to the integer forms of ALL
        found = None
        for l in ALL:
            if l[0] * cy == l[1] * cx and l[0] * cc == l[2] * cx and l[1] * cc == l[2] * cy:
                found = l
                lam = Rational(cx, l[0]) if l[0] != 0 else Rational(cy, l[1])
        assert found is not None, ('pole along a non-cell line', f)
        c0 *= lam ** e
        poles[found] = poles.get(found, 0) + e
    for l in ALL:
        poles.setdefault(l, 0)
    pn = Poly(expand(nu_ / c0), dX, dY)
    A = []
    for k in range(m + 1):
        coeff = pn.coeff_monomial(dX**k * dY**(m - k))
        pc = Poly(coeff, X, Y) if coeff != 0 else None
        dct = {}
        if pc is not None:
            for (i, j), val in pc.terms():
                q = Rational(val)
                dct[(i, j)] = Fraction(int(q.p), int(q.q))
        A.append(dct)
    return A, poles

def main(path):
    data = load(path)
    m = 20
    print('Written by an AI model (agent G1C), not read by a person.')
    print('eta20_check.py: independent regularity check of eta_20 (round 17 data) with own code and criterion.')
    print()
    print('Part 1. Line conditions (L) along all nine cell lines, Den^10 normalisation, m = 20.')
    ok_eta_lines = line_checks(data['eta20'], m, 'eta20')
    ok_row1_lines = line_checks(data['row1'], m, 'row1')
    # negative control: perturb one coefficient of A_0 of eta20 by +1 at a monomial with x-order 0 at x = 1
    bad = [dict(Ak) for Ak in data['eta20']]
    bad[0][(0, 30)] = bad[0].get((0, 30), 0) + 1
    print('  negative control (eta20 with A_0 += y^30):')
    ok_bad_lines = line_checks(bad, m, 'eta20+y^30 A_0')
    print('  time %.1f s' % (time.time() - T0))
    print()
    print('Part 2. Node criterion (N) at affine triple points.')
    poles20 = {l: 10 for l in ALL}
    E, al, be, a, b, da, db = symbols('E alpha beta a b da db')
    # controls from M3 section 10.4 (chart E = 1)
    u0 = a * db - b * da
    D8 = (1 - a**2) * (1 - b**2) * (1 - (a - b)**2) * (1 - (a + b)**2)
    num4 = u0**4 - a**2 * db**4 - b**2 * da**4 - 3 * (a**2 + b**2) * da**2 * db**2 + 4 * a * b * da * db * (da**2 + db**2) + 3 * da**2 * db**2
    A4, poles4 = tensor_from_E1chart(num4, D8, 4)
    print('  omega_4 in the (x,y) chart: pole orders along the cell lines', {str(k): vv for k, vv in poles4.items() if vv})
    print('  omega_4 line conditions:')
    # line_checks assumes uniform poles m/2; check omega_4 separately with its own poles
    def line_checks_general(A, mm, poles, label):
        okall = True
        for c in (-1, 0, 1):
            for (L, sw, idx) in ((LX[c], False, 'x'), (LY[c], True, 'y')):
                P = poles[L]
                bad = []
                for k in range(mm + 1):
                    K = k if not sw else mm - k
                    need = P - K // 2
                    Ak = {kk: val for kk, val in A[k].items()}
                    Ak = swap(Ak) if sw else Ak
                    # clear denominators
                    j = ord_shift_x({kk: Fraction(val) for kk, val in Ak.items()}, c, need) if need > 0 else None
                    if j is not None:
                        bad.append((k, j, need))
                okall &= not bad
                print('  [%s] line %s = %d: %s' % (label, idx, c, 'OK' if not bad else 'FAIL %s' % bad[:3]))
        B = B_of(A, mm)
        for c in (-2, 0, 2):
            P = poles[LZ[c]]
            bad = []
            for K in range(mm + 1):
                need = P - K // 2
                j = ord_shift_z({kk: Fraction(val) for kk, val in B[K].items()}, c, need) if need > 0 else None
                if j is not None:
                    bad.append((K, j, need))
            okall &= not bad
            print('  [%s] line x+y = %d: %s' % (label, c, 'OK' if not bad else 'FAIL %s' % bad[:3]))
        return okall
    ok4 = line_checks_general(A4, 4, poles4, 'omega4')
    res = {}
    for (x0, y0) in ((0, 0), (-1, 1), (1, 1)):
        res[('omega4', x0, y0)] = node(A4, 4, x0, y0, poles4, 'omega4')
    # omega_3: numerator u0^3 - a db^3 + b da^3, factor sqrt((1-a^2)(1-b^2)) / D.  At (x,y) = (-1,1) (E = 0,
    # alpha = beta) the square root is sqrt(x y (z^2/4 - 1)) / (z/2)^2 with x y (z^2/4 - 1) = 1 at the point: a
    # holomorphic unit there, so only (z/2)^(-2) is kept.
    X_, Y_ = symbols('X Y')
    num3 = u0**3 - a * db**3 + b * da**3
    # (1-a^2)(1-b^2) = x y (z^2/4 - 1) / (z/2)^4 in the (x,y) chart; keep 1/(z/2)^2 = 1/(1/b)^2 = b^2... careful:
    # E = 1 chart: z/2 = E/beta = 1/b, so (z/2)^(-2) = b^2.
    A3, poles3 = tensor_from_E1chart(num3 * b**2, D8, 3)
    print('  omega_3 (unit square-root factor dropped; valid only near (-1,1)): poles', {str(k): vv for k, vv in poles3.items() if vv})
    res[('omega3', -1, 1)] = node(A3, 3, -1, 1, poles3, 'omega3 [NEGATIVE control]')
    print('  time %.1f s' % (time.time() - T0))
    for (x0, y0) in ((0, 0), (1, 1), (-1, 1), (1, -1), (-1, -1)):
        res[('eta20', x0, y0)] = node(data['eta20'], m, x0, y0, poles20, 'eta20')
        print('  time %.1f s' % (time.time() - T0))
    for (x0, y0) in ((1, 1),):
        res[('row1', x0, y0)] = node(data['row1'], m, x0, y0, poles20, 'row1')
    # negative control at the node: change the coefficient of x^18 in A_0 (degree 18 at (0,0))
    bad2 = [dict(Ak) for Ak in data['eta20']]
    mons18 = sorted(mn for mn in bad2[10] if mn[0] + mn[1] == 18)
    mn = mons18[0]
    bad2[10][mn] += 1
    res[('eta20pert', 0, 0)] = node(bad2, m, 0, 0, poles20, 'eta20 with A_10[%s] += 1 [NEGATIVE control]' % (mn,))
    print()
    print('Summary')
    print('  eta20 line conditions on the nine cell lines:', ok_eta_lines)
    print('  row1  line conditions on the nine cell lines:', ok_row1_lines)
    print('  perturbed eta20 fails a line condition (expected True):', not ok_bad_lines)
    print('  omega4 line conditions (positive control):', ok4)
    for key, val in res.items():
        print('  node', key, '(holomorphic, regular) =', val)
    print('  total time %.1f s' % (time.time() - T0))

if __name__ == '__main__':
    main(sys.argv[1])
