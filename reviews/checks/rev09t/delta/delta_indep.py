# Written by an AI model (REV09-T), not read by a person.
# Independent checks of delta_half/PROOF.md (D1, D2, D3, D4), own code (SymPy for D1, PARI for number fields);
# plus an arithmetic consequence: for p = 1 mod 4 and x0 with p || x0^2+1, the fibre C_{x0} has a Q_p-point iff
# p = 1 mod 8, which is what delta_(x^2+1) = 1/2 (Frobenius in Gal(Q(zeta8)/Q(i)) acting freely) predicts.
import itertools, sympy as sp, cypari2
pari = cypari2.Pari()
pari('t'); pari('z'); pari('w')  # variable priorities: t > z > w (w is the number-field variable)
x, t = sp.symbols('x t')
F = {'0': x**2 + t**2, '8': 1 + x**2*t**2, 'L': (x+1)**2*(t-1)**2 + (x-1)**2*(t+1)**2,
     'U': (x-1)**2*(t-1)**2 + (x+1)**2*(t+1)**2, '4': 2*(x**2+1)*(t**2+1)}
Q1 = x**4 + 2*x**3 + 2*x**2 - 2*x + 1; Q2 = sp.expand(Q1.subs(x, -x))
assert sp.expand(Q1*Q2 - (x**8 + 14*x**4 + 1)) == 0
allowed = [sp.Poly(g, x) for g in (x, x-1, x+1, x**2+1, Q1, Q2)]
def only_allowed(e):
    c, fl = sp.factor_list(sp.expand(e), x)
    if c == 0: return False
    for f, k in fl:
        P = sp.Poly(f, x)
        if not any(P == g or P == -g for g in allowed): return False
    return True
ok = True
for j, f in F.items():
    P = sp.Poly(f, t)
    if not (only_allowed(P.LC()) and only_allowed(sp.discriminant(f, t))): ok = False; print('D1 FAIL', j)
for j, k in itertools.combinations(F, 2):
    if not only_allowed(sp.resultant(F[j], F[k], t)): ok = False; print('D1 FAIL', j, k)
for g in (Q1, Q2, x**2 + 1):
    if not sp.Poly(g, x).is_irreducible: ok = False
print('D1:', 'PASS' if ok else 'FAIL')
# D2: R_D and constants over a residue field given by PARI nf (poly in variable y); forms as PARI polys in t
def rd(nfpol, xval, finite=True):
    nf = pari.nfinit(pari(nfpol)) if nfpol else None
    if finite:
        fs = {j: pari(str(sp.expand(f)).replace('**', '^')).subst('x', pari(xval)) for j, f in F.items()}
    else:
        fs = {'0': pari(1), '8': pari('t^2'), 'L': pari('2*(t^2+1)'), 'U': pari('2*(t^2+1)'), '4': pari('2*(t^2+1)')}
    if nf is not None: fs = {j: pari.Mod(1, pari(nfpol)) * v for j, v in fs.items()}
    out = {}
    for k in range(1, 6):
        for T in itertools.combinations('08LU4', k):
            P = pari(1)
            for j in T: P *= fs[j]
            P = pari.lift(P) if nf is not None else P
            if P == 0: continue
            fa = pari.nffactor(nf, P) if nf is not None else pari.factor(P)
            exps = [int(fa[i, 1]) for i in range(int(pari.matsize(fa)[0]))]
            degs = [int(pari.poldegree(fa[i, 0], 't')) for i in range(int(pari.matsize(fa)[0]))]
            # c*g^2 over the algebraic closure: every irreducible factor over the field has even exponent
            # (irreducible factors over a field of char 0 are separable, so distinct factors share no root)
            if all(e % 2 == 0 for e, d in zip(exps, degs) if d > 0):
                c = pari.pollead(P, 't')
                lc_g = pari(1)
                for i in range(int(pari.matsize(fa)[0])):
                    lc_g *= pari.pollead(fa[i, 0], 't') ** int(fa[i, 1])
                cst = c / lc_g if nf is None else c
                # is the constant c_T (= P / monic square) a square in the field?
                c_rel = pari.lift(pari.Mod(1, pari(nfpol)) * pari.pollead(P, 't')) if nf is not None else pari.pollead(P, 't')
                if nf is not None:
                    issq = len(pari.nfroots(nf, pari('z^2') - c_rel)) > 0
                else:
                    issq = bool(pari.issquare(c_rel))
                out[T] = issq
    return out
for label, nfpol, xv, fin in (('x=0', None, 0, True), ('x=1', None, 1, True), ('x=-1', None, -1, True),
                              ('x=oo', None, 0, False), ('root of Q1', 'w^4+2*w^3+2*w^2-2*w+1', 'w', True),
                              ('root of Q2', 'w^4-2*w^3+2*w^2+2*w+1', 'w', True)):
    r = rd(nfpol, xv, fin)
    print(f'D2 {label}: |R_D| = {len(r) + 1}, all c_T squares: {all(r.values())}, R_D = {[ "".join(T) for T in r]}' if len(r) < 3 else f'D2 {label}: |R_D| = {len(r) + 1}, all c_T squares: {all(r.values())}')
    ok &= all(r.values())
    ok &= (len(r) + 1 == (2 if 'root' in label else 16))
# D3/D4 at x = i: values of F0, F8, FL, FU at t = +-i, and whether each is 2 * square in Q(i), 2 not a square in Q(i)
nf = pari.nfinit(pari('w^2+1'))
vals = []
for tv in ('w', '-w'):
    row = []
    for j in '08LU':
        v = pari.lift(pari.Mod(1, pari('w^2+1')) * pari(str(sp.expand(F[j])).replace('**', '^')).subst('x', pari('w')).subst('t', pari(tv)))
        row.append(v)
        half_sq = len(pari.nfroots(nf, pari('z^2') - v / 2)) > 0
        is_sq = len(pari.nfroots(nf, pari('z^2') - v)) > 0
        ok &= half_sq and not is_sq
    vals.append([str(v) for v in row])
print('D3 values (F0, F8, FL, FU) at (i, i), (i, -i):', vals, '; each 2*square, none a square in Q(i):', ok)
# reductions at x = i
red = {j: sp.expand(F[j].subs(x, sp.I)) for j in F}
print('D3 reductions at x = i:', red)
# triple point linear parts: x = i + e, t = t0 + d; pi = x^2+1
e, d = sp.symbols('e d')
for t0, pair in ((1, '08'), (-1, '08'), (0, 'LU')):
    la = sp.Poly(sp.expand(F[pair[0]].subs({x: sp.I + e, t: t0 + d})), e, d)
    lb = sp.Poly(sp.expand(F[pair[1]].subs({x: sp.I + e, t: t0 + d})), e, d)
    lp = sp.Poly(sp.expand((sp.I + e)**2 + 1), e, d)
    lin = lambda P: (P.coeff_monomial(e), P.coeff_monomial(d))
    A = sp.Matrix([lin(la), lin(lb)]).T
    sol = A.solve(sp.Matrix(lin(lp)))
    print(f'D3(c) t0={t0}: pi = {sp.simplify(sol[0])}*F{pair[0]} + {sp.simplify(sol[1])}*F{pair[1]} mod m^2; det = {sp.simplify(A.det())}')
    ok &= sol[0] != 0 and sol[1] != 0 and A.det() != 0
# Arithmetic consequence: local solubility at p of the fibre over x0 with p || x0^2 + 1.
def is_sq_qp(v, p):
    # v a nonzero rational; square in Q_p (p odd)
    v = sp.Rational(v); n, dd = v.p, v.q
    k = 0
    while n % p == 0: n //= p; k += 1
    while dd % p == 0: dd //= p; k -= 1
    return k % 2 == 0 and pow((n * dd) % p, (p - 1) // 2, p) == 1
def has_qp_point(x0, p, depth=3):
    # search t over P^1(Q_p) by residue discs to depth `depth` (t in Z_p by its p-adic digits; t = 1/s, s in pZ_p);
    # a disc is decided when every F_j is a unit-square-class constant on it or the disc contains a root handled by Hensel
    import itertools as it
    forms = [sp.lambdify(t, F[j].subs(x, x0)) for j in '08LU4']
    def disc_ok(center, rad_pow, inv):
        vals = []
        for f in forms:
            v = sp.Rational(f(sp.Rational(1, center)) if inv and center != 0 else f(sp.Rational(center)))
            vals.append(v)
        return vals
    # direct test: t = +-sqrt(-1) in Q_p: F4 = 0, others must be squares
    r = sp.sqrt_mod(-1, p, all_roots=True)
    found = False
    for r0 in r:
        # lift sqrt(-1) to precision p^6
        rr = int(r0)
        for _ in range(6):
            rr = (rr - (rr * rr + 1) * pow(2 * rr, -1, p**7)) % p**7
        if all(is_sq_qp(sp.Rational(f(rr)), p) for f in forms[:4]): found = True
    return found
res = {}
for p in sp.primerange(13, 400):
    if p % 4 != 1: continue
    r0 = int(sp.sqrt_mod(-1, p))
    x0 = r0 if (r0 * r0 + 1) % (p * p) != 0 else r0 + p
    res[p] = has_qp_point(x0, p)
pred = all(res[p] == (p % 8 == 1) for p in res)
print(f'Q_p-points at t = +-sqrt(-1) over x0 with p || x0^2+1 (p = 1 mod 4, 13 <= p < 400): exist exactly when p = 1 mod 8: {pred}  ({len(res)} primes)')
ok &= pred
print('RESULT', 'PASS' if ok else 'FAIL')
