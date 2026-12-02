"""REFG1B (AI model): exact exclusion of the 9 quintic configurations missing from G1C's list, after a hand
reduction of the 'special' row (the row whose triple point P_r carries two odd points, or T2 plus T1/D1 on its tangent
line).  Notation: cell (i,j) form f_ij = X_i + j B (X_i = E + i al, B = beta); rows i = -1, 0, 1 have triple points
P_-1 = (1:1:0), P_0 = (0:1:0), P_1 = (1:-1:0), all on beta = 0; X_-1 + X_1 = 2 X_0.  In all nine configurations the
two other rows each carry one T point (all three lines odd there), and every cell line has exactly one odd point.
Binary quintic forms are coefficient lists [c5, ..., c0] (c5 = coefficient of t^5); p = oo is the point where c5
is the value.  Odd points: p1 = 0, p2 = oo (the special row's two points), p3 = 1 (T over P_{i1}), p4 = lam
(T over P_{i2}), i1 < i2 the two other rows.
Conditions used (all necessary):
  special row: closed-form parametrisation f = L * S^2 with forced roots (see the pattern functions);
  B(p3) = B(p4) = 0 (P_{i1}, P_{i2} lie on beta = 0);
  other rows: for each line, f = (t - p_row) * (forced roots)^2 * Q with Q = const * square: synthetic division,
  remainders = 0, then the two-ended identities (Q quartic) / discriminant (Q quadratic);
  Rabinowitsch y * lam * (lam - 1) * (special-row normalisation) - 1 where lam is free.
usage: python3 -I m9_hand.py N   (N = 1..9, numbering of refg1b.md)"""
import sys, time
import sympy as sp
t, lam, q, y = sp.symbols('t lam q y')
u = sp.symbols('u0:12')
def coeffs5(expr):
    P = sp.Poly(sp.expand(expr), t)
    assert P.degree() <= 5
    return [P.coeff_monomial(t**k) for k in range(5, -1, -1)]
def syndiv(co, pt):
    """divide binary form (co = [c_n..c_0]) by the linear form of pt (0, 'oo', or a value); return (quotient, rem)"""
    n = len(co) - 1
    if pt == 0:
        return co[:n], co[n]
    if pt == 'oo':
        return co[1:], co[0]
    g = [co[0]]
    for j in range(1, n):
        g.append(sp.expand(co[j] + pt * g[-1]))
    return g, sp.expand(co[n] + pt * g[-1])
def sqcond(co):
    m = len(co) - 1
    if m == 4:
        g0, g1, g2, g3, g4 = co
        return [g1*(4*g0*g2 - g1**2) - 8*g0**2*g3, (4*g0*g2 - g1**2)**2 - 64*g0**3*g4,
                g3*(4*g4*g2 - g3**2) - 8*g4**2*g1, (4*g4*g2 - g3**2)**2 - 64*g4**3*g0]
    if m == 2:
        return [co[1]**2 - 4*co[0]*co[2]]
    assert m == 0
    return []
def other_row_conditions(F, ptrow, forced):
    """F: binary quintic (list); the line's odd point ptrow (simple factor); forced: points where F has even order >= 2"""
    eqs = []
    co, r = syndiv(F, ptrow); eqs.append(r)
    for pt in forced:
        co, r = syndiv(co, pt); eqs.append(r)
        co, r = syndiv(co, pt); eqs.append(r)
    eqs += sqcond(co)
    return eqs
def run(N):
    eqs = []; extra_gens = []; rab = sp.Integer(1); qrel = []
    # ---------------- special rows -------------------------------------------------------------
    if N in (1, 8):      # pattern A: T1 (odd X-B) at p1 = 0, T2 (odd X, X+B) at p2 = oo over P_r
        r = -1 if N == 1 else 0
        X = t**2*(t - q)**2; B = t**2*(t**2 + 6*q*t + q**2)
        qrel = [q**2 + 6*q + 1]; LAM = q**2; extra_gens = [q]
        forcedQ = {}
    elif N in (2, 9):    # pattern B: T1 (odd X) at p1 = 0, T2 (odd X-B, X+B) at p2 = oo
        r = -1 if N == 2 else 0
        X = -2*q*t**3; B = -t**2*(t**2 + q**2)
        qrel = [q**2 + 1]; LAM = sp.Integer(-1); extra_gens = [q]
        forcedQ = {}
    elif N in (4, 7):    # pattern C: T2 at p1 = 0 (odd a, b; tangent c even), T1 at Q on c at p2 = oo (odd c)
        # f_c = t^2 (order 2 at 0, 3 at oo; scaling normalised), f_a = t Sa^2, f_b = t Sb^2
        Sa = u[0] + u[1]*t + u[2]*t**2; Sb = u[3] + u[4]*t + u[5]*t**2
        extra_gens = list(u[:6]); LAM = lam
        if N == 4:   # row -1: a = X-B (-1,-1), b = X (-1,0), c = X+B (-1,1); Q = (0:1:1) on (0,0), (1,-1)
            r = -1; fa = t*Sa**2; fb = t*Sb**2; fc = t**2
            X = fb; B = sp.expand((fc - fa)/2)
            eqs += coeffs5(fa + fc - 2*fb)
            forcedQ = {(0, 0): ['oo'], (1, -1): ['oo']}
        else:        # N = 7, row 0: a = X-B (0,-1), b = X+B (0,1), c = X (0,0); Q = (0:0:1) on (-1,0), (1,0)
            r = 0; fa = t*Sa**2; fb = t*Sb**2; fc = t**2
            X = fc; B = sp.expand((fb - fa)/2)
            eqs += coeffs5(fa + fb - 2*fc)
            forcedQ = {(-1, 0): ['oo'], (1, 0): ['oo']}
    elif N in (3, 5, 6): # pattern D: T2 at p1 = 0 (odd a, b; tangent c), D1 at Q on c at p2 = oo (odd c)
        Sa = u[0] + u[1]*t + u[2]*t**2; Sb = u[3] + u[4]*t + u[5]*t**2
        extra_gens = list(u[:8]); LAM = lam
        fa = t*Sa**2; fb = t*Sb**2; fc = t**2*(u[6] + u[7]*t)**2
        if N == 3:   # row -1: a = (-1,-1) X-B, b = (-1,0) X, c = (-1,1) X+B; Q = (1:2:1), d = (0,-1)
            r = -1; X = fb; B = sp.expand((fc - fa)/2); eqs += coeffs5(fa + fc - 2*fb)
            forcedQ = {(0, -1): ['oo']}
        elif N == 5: # row -1: a = (-1,-1) X-B, b = (-1,1) X+B, c = (-1,0) X; Q = (1:1:1), d = (0,-1)
            r = -1; X = fc; B = sp.expand((fb - fa)/2); eqs += coeffs5(fa + fb - 2*fc)
            forcedQ = {(0, -1): ['oo']}
        else:        # N = 6, row 0: a = (0,0) X, b = (0,1) X+B, c = (0,-1) X-B; Q = (1:1:1), d = (-1,0)
            r = 0; X = fa; B = sp.expand((fb - fc)/2); eqs += coeffs5(fc + fb - 2*fa)
            forcedQ = {(-1, 0): ['oo']}
        rab = None   # handled by the case split below
    others = [i for i in (-1, 0, 1) if i != r]
    pts_of_row = {others[0]: 1, others[1]: LAM}
    # B vanishes at p3, p4
    eqs += [sp.expand(B.subs(t, 1)), sp.expand(B.subs(t, LAM))]
    # the other rows: X_i unknowns
    xv = sp.symbols('x0:6')
    if r == -1:
        X0 = sum(xv[k]*t**k for k in range(6)); Xrow = {0: X0, 1: sp.expand(2*X0 - X)}
    else:   # r == 0
        Xm = sum(xv[k]*t**k for k in range(6)); Xrow = {-1: Xm, 1: sp.expand(2*X - Xm)}
    for i in others:
        for j in (-1, 0, 1):
            F = coeffs5(Xrow[i] + j*B)
            eqs += other_row_conditions(F, pts_of_row[i], forcedQ.get((i, j), []))
    gens = list(xv) + extra_gens + ([lam] if LAM == lam else []) + [y]
    base = [sp.expand(e_) for e_ in eqs if sp.expand(e_) != 0] + qrel
    cases = []
    if N in (3, 5, 6):
        cases = [('u7 = 1', [u[7] - 1]), ('u7 = 0, u6 = 1', [u[7], u[6] - 1])]
    elif N in (4, 7):
        cases = [('', [])]
    else:
        cases = [('', [])]
    allunit = True
    # no base point at the odd points: for each p_k a cell line not through its image has nonzero value there
    def lineform(i, j):
        if i == r:
            return {-1: X - B, 0: X, 1: X + B}[j]
        return Xrow[i] + j*B
    def value_at(F, pt):
        if pt == 'oo':
            return sp.Poly(sp.expand(F), t).coeff_monomial(t**5)
        return sp.expand(F.subs(t, pt))
    nb = sp.Integer(1)
    # p1 = 0 and p2 = oo are over P_r / Q (special row); p3 over P_{i1}, p4 over P_{i2}: a line of another row is not
    # through P_r; a line of row r is not through P_{i1}, P_{i2}; for p2 (image P_r or Q) use a line of another row
    # that is not through Q
    lines_not_Q = [(i, j) for i in others for j in (-1, 0, 1) if (i, j) not in forcedQ]
    nb *= value_at(lineform(others[0], 0), 0)
    nb *= value_at(lineform(*lines_not_Q[0]), 'oo')
    nb *= value_at(lineform(r, 0), 1)
    nb *= value_at(lineform(r, 0), LAM)
    for name, extra in cases:
        rabin = [sp.expand(y*nb*(lam*(lam - 1) if LAM == lam else 1)) - 1]
        sys_ = [sp.expand(x.subs(dict(zip([u[7], u[6]], [1, sp.Symbol('u6')]))) if False else x) for x in base] + extra + rabin
        t0 = time.time()
        G = sp.groebner(sys_, *gens, order='grevlex')
        unit = list(G.exprs) == [1]
        allunit &= unit
        print('config #%d %s: %d equations, %d unknowns -> %s (%.1f s)' % (N, name, len(sys_), len(gens),
              'UNIT IDEAL over Q' if unit else 'PROPER (%d elements)' % len(G.exprs), time.time() - t0), flush=True)
        if not unit:
            print('   first elements:', [str(g)[:120] for g in G.exprs[:8]])
    return allunit
if __name__ == '__main__':
    print('config', sys.argv[1], '->', 'EXCLUDED' if run(int(sys.argv[1])) else 'NOT EXCLUDED')
